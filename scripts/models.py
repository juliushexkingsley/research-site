"""The AI model meta: a tier list and category rankings from the Artificial Analysis free API.

    AA_API_KEY=... python scripts/models.py           fetch, write _data/meta/ai_models.json
    python scripts/models.py --from-file resp.json    build from a saved API response (no key)
    python scripts/models.py --dry-run                print instead of writing

No key set → prints a notice and exits 0, leaving the current data in place (the site keeps
showing the last good tier list). Data: Artificial Analysis (attribution required, shown on the page).

Security (docs/SECURITY.md): fetches only https://artificialanalysis.ai/api/v2/language/models/free,
with a size cap and a page cap; the key comes from the environment, never a file or the output;
every string from the API is cleaned (control characters dropped, length capped) and the page
template HTML-escapes it; numbers must be finite and in range or the model is skipped.
"""

from __future__ import annotations

import json
import math
import os
import re
import sys
import urllib.request
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_data" / "meta" / "ai_models.json"
API = "https://artificialanalysis.ai/api/v2/language/models/free"
MAX_BYTES = 5_000_000
MAX_PAGES = 10          # 200 models a page; the free tier allows 100 requests a day
# Tier = how far below the leader a model scores. Relative bands keep the list meaningful when a
# new index version shifts every score; with a leader at 58 they give the familiar 54+/50/43/38/30/23.
TIERS = [("SSS", 4), ("SS", 8), ("S", 15), ("A", 20), ("B", 28), ("C", 35)]
TOP_N = 10
VARIANT = re.compile(r"\s*\([^()]*\)\s*$")   # "Claude Opus 5.5 (max with fallback)" → "Claude Opus 5.5"


def clean(text: object, limit: int = 80) -> str:
    """A display-safe string: no control characters, at most `limit` characters."""
    s = "".join(ch for ch in str(text or "") if ch.isprintable())
    return s.strip()[:limit]


def number(value: object, low: float, high: float) -> float | None:
    """A finite number within [low, high], else None (bad or missing data never ranks)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    v = float(value)
    return v if math.isfinite(v) and low <= v <= high else None


def parse(response: dict) -> list[dict]:
    """API models → flat records; models without an intelligence score are dropped."""
    out = []
    for m in response.get("data") or []:
        if not isinstance(m, dict):
            continue
        ev, price, perf = (m.get(k) if isinstance(m.get(k), dict) else {} for k in ("evaluations", "pricing", "performance"))
        creator = m.get("model_creator") if isinstance(m.get("model_creator"), dict) else {}
        score = number(ev.get("artificial_analysis_intelligence_index"), 0, 100)
        if score is None or not clean(m.get("name")):
            continue
        out.append({
            "name": clean(m.get("name")),
            "base": VARIANT.sub("", clean(m.get("name"))),
            "by": clean(creator.get("name"), 40),
            "released": clean(m.get("release_date"), 10),
            "intelligence": score,
            "coding": number(ev.get("artificial_analysis_coding_index"), 0, 100),
            "agentic": number(ev.get("artificial_analysis_agentic_index"), 0, 100),
            "price_in": number(price.get("price_1m_input_tokens"), 0, 10_000),
            "price_out": number(price.get("price_1m_output_tokens"), 0, 10_000),
            "speed": number(perf.get("median_output_tokens_per_second"), 0, 100_000),
        })
    return out


def best_variants(models: list[dict], key: str = "intelligence") -> list[dict]:
    """One entry per model family: its best-scoring variant (reasoning effort levels collapse)."""
    best: dict[str, dict] = {}
    for m in models:
        if m[key] is not None and (m["base"] not in best or m[key] > best[m["base"]][key]):
            best[m["base"]] = m
    return sorted(best.values(), key=lambda m: (-m[key], m["base"]))


def item(m: dict, key: str, unit: str = "") -> dict:
    v = m[key]
    shown = f"{v:.0f}" if key != "value" else f"{v:.1f}"
    return {"name": m["base"], "by": m["by"], "score": shown + unit}


def tiers(models: list[dict]) -> list[dict]:
    ranked = best_variants(models)
    if not ranked:
        return []
    top = round(ranked[0]["intelligence"])
    result, floor_above = [], math.inf
    for name, gap in TIERS:
        floor = top - gap
        members = [m for m in ranked if floor <= round(m["intelligence"]) < floor_above]
        upper = "+" if floor_above == math.inf else f"–{floor_above - 1:.0f}"
        result.append({"tier": name, "range": f"{floor:.0f}{upper}", "items": [item(m, "intelligence") for m in members]})
        floor_above = floor
    return result


def categories(models: list[dict]) -> list[dict]:
    """Top lists beyond raw intelligence. Value and speed only count capable models (within 20 of the top)."""
    families = best_variants(models)
    if not families:
        return []
    bar = families[0]["intelligence"] - 20
    capable = [m for m in families if m["intelligence"] >= bar]
    for m in capable:
        m["value"] = m["intelligence"] / m["price_out"] if m["price_out"] else None
    lists = [
        ("Best for coding", "Artificial Analysis Coding Index", best_variants(models, "coding"), "coding", ""),
        ("Best for agents", "Artificial Analysis Agentic Index", best_variants(models, "agentic"), "agentic", ""),
        ("Best value", "intelligence points per $1 of output tokens (1M)", sorted(
            (m for m in capable if m.get("value")), key=lambda m: -m["value"]), "value", ""),
        ("Fastest", "median output tokens per second", sorted(
            (m for m in capable if m["speed"]), key=lambda m: -m["speed"]), "speed", " tok/s"),
    ]
    return [{"title": t, "measure": how, "items": [item(m, k, u) for m in ms[:TOP_N]]} for t, how, ms, k, u in lists]


def build(models: list[dict], index_version: str, as_of: str) -> dict:
    return {
        "title": "AI models",
        "as_of": as_of,
        "source": "Artificial Analysis Intelligence Index",
        "source_url": "https://artificialanalysis.ai/leaderboards/models",
        "index_version": clean(index_version, 20),
        "method": "Each model family's best variant, tiered by how far it scores below the current leader.",
        "tiers": tiers(models),
        "lists": categories(models),
        "count": len(best_variants(models)),
    }


def fetch(key: str) -> dict:
    """All pages of the free endpoint, merged."""
    merged: dict = {"data": []}
    for page in range(1, MAX_PAGES + 1):
        req = urllib.request.Request(f"{API}?page={page}", headers={"x-api-key": key, "User-Agent": "research-site-meta/0.1"})
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("response larger than the size cap")
        body = json.loads(raw)
        merged["data"] += body.get("data") or []
        merged["intelligence_index_version"] = body.get("intelligence_index_version", "")
        if not (body.get("pagination") or {}).get("has_more"):
            break
    return merged


def main(argv: list[str]) -> int:
    if "--from-file" in argv:
        response = json.loads(Path(argv[argv.index("--from-file") + 1]).read_text(encoding="utf-8"))
    elif key := os.environ.get("AA_API_KEY", "").strip():
        response = fetch(key)
    else:
        print("AA_API_KEY not set: keeping the current data (add the key as a repository secret to update).")
        return 0
    version = number(response.get("intelligence_index_version"), 0, 1000)  # the API sends a number, e.g. 4.3
    data = build(parse(response), f"{version:g}" if version is not None else "", datetime.now(UTC).strftime("%Y-%m-%d"))
    if not data["tiers"]:
        print("no models with scores: keeping the current data")
        return 1
    text = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
    if "--dry-run" in argv:
        print(text)
        return 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {data['count']} model families")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
