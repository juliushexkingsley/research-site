"""The cybersecurity meta: which vendors attackers are exploiting now, from CISA's KEV catalog.

    python scripts/kev_meta.py              fetch the catalog, write _data/meta/cybersecurity.json
    python scripts/kev_meta.py --dry-run    print instead of writing

A vendor's tier = how many of its vulnerabilities CISA added to the Known Exploited Vulnerabilities
catalog in the last 90 days, relative to the most-exploited vendor: S = half the top count or
more, A = a third, B = at least 2. Vendors with a single entry are counted, not listed. No key needed; public US government data.

Security (docs/SECURITY.md): fetches only CISA's feed URL over https with a size cap; every field
is cleaned (control characters dropped, length capped) and the template HTML-escapes it; CVE IDs
must match the CVE pattern before they are shown or linked.
"""

from __future__ import annotations

import json
import math
import re
import sys
import urllib.request
from collections import Counter
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_data" / "meta" / "cybersecurity.json"
KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
MAX_BYTES = 30_000_000
WINDOW_DAYS = 90
CVE = re.compile(r"CVE-\d{4}-\d{4,}")


def clean(text: object, limit: int = 60) -> str:
    return "".join(ch for ch in str(text or "") if ch.isprintable()).strip()[:limit]


def recent(catalog: dict, today: date) -> list[dict]:
    """Entries added in the window, newest first; malformed rows are skipped."""
    since = (today - timedelta(days=WINDOW_DAYS)).isoformat()
    rows = []
    for v in catalog.get("vulnerabilities") or []:
        if not isinstance(v, dict):
            continue
        added, cve = clean(v.get("dateAdded"), 10), clean(v.get("cveID"), 20)
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", added) and added >= since and CVE.fullmatch(cve):
            rows.append({"cve": cve, "added": added, "vendor": clean(v.get("vendorProject")),
                         "product": clean(v.get("product")),
                         "ransomware": clean(v.get("knownRansomwareCampaignUse")).lower() == "known"})
    return sorted(rows, key=lambda r: (r["added"], r["cve"]), reverse=True)


def tiers(rows: list[dict]) -> list[dict]:
    counts = Counter(r["vendor"] for r in rows if r["vendor"])
    if not counts:
        return []
    top = counts.most_common(1)[0][1]
    s_floor = max(math.ceil(top / 2), 2)
    a_floor = max(min(math.ceil(top / 3), s_floor - 1), 2)
    floors = [("S", s_floor), ("A", a_floor), ("B", 2)]   # distinct whole numbers; 1 entry is noise
    products: dict[str, Counter] = {}
    for r in rows:
        products.setdefault(r["vendor"], Counter())[r["product"]] += 1
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    result, upper = [], math.inf
    for name, floor in floors:
        if floor >= upper:
            continue
        members = [(v, n) for v, n in ranked if floor <= n < upper]
        label = f"{floor}+" if upper == math.inf else (f"{floor}" if floor == upper - 1 else f"{floor}–{upper - 1}")
        result.append({"tier": name, "range": label,
                       "items": [{"name": v, "by": products[v].most_common(1)[0][0], "score": str(n)} for v, n in members]})
        upper = floor
    return result


def singles(rows: list[dict]) -> int:
    return sum(1 for n in Counter(r["vendor"] for r in rows if r["vendor"]).values() if n == 1)


def lists(rows: list[dict]) -> list[dict]:
    prods = Counter(f"{r['vendor']} {r['product']}".strip() for r in rows)
    ransom = Counter(r["vendor"] for r in rows if r["ransomware"])
    return [
        {"title": "Most exploited products", "measure": f"KEV additions, last {WINDOW_DAYS} days",
         "items": [{"name": p, "by": "", "score": str(n)} for p, n in prods.most_common(10)]},
        {"title": "Used by ransomware", "measure": "vendors with KEV entries tied to ransomware campaigns",
         "items": [{"name": v, "by": "", "score": str(n)} for v, n in ransom.most_common(10)]},
        {"title": "Newest exploited", "measure": "latest KEV additions",
         "items": [{"name": r["cve"], "by": f"{r['vendor']} {r['product']}".strip(), "score": r["added"]} for r in rows[:10]]},
    ]


def build(catalog: dict, today: date) -> dict:
    rows = recent(catalog, today)
    return {
        "title": "Cybersecurity: what attackers exploit",
        "as_of": today.isoformat(),
        "source": "CISA Known Exploited Vulnerabilities catalog",
        "source_url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog",
        "index_version": clean(catalog.get("catalogVersion"), 20),
        "method": f"Vendors tiered by vulnerabilities CISA confirmed exploited in the last {WINDOW_DAYS} days "
                  f"({len(rows)} entries), relative to the most-exploited vendor; {singles(rows)} vendors with one "
                  "entry each are not listed. The product under each vendor is its most-hit one.",
        "tiers": tiers(rows),
        "lists": lists(rows),
    }


def fetch() -> dict:
    req = urllib.request.Request(KEV_URL, headers={"User-Agent": "research-site-meta/0.1"})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("catalog larger than the size cap")
    return json.loads(raw)


def main(argv: list[str]) -> int:
    data = build(fetch(), datetime.now(UTC).date())
    if not data["tiers"]:
        print("no recent entries: keeping the current data")
        return 1
    text = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
    if "--dry-run" in argv:
        print(text)
        return 0
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {sum(len(t['items']) for t in data['tiers'])} vendors")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
