"""Patch notes for the metas: what changed in each tier list since the last run, like a game's.

    python scripts/patch_notes.py            compare every _data/meta/*.json with its last snapshot,
                                             log the changes, refresh the snapshots
    python scripts/patch_notes.py --dry-run  print the new entries only

Snapshots live in _meta_snapshots/ (an underscore folder: Jekyll neither publishes nor loads it).
Idempotent: a second run with no data change logs nothing. Works for automatic metas and hand
edits alike. Security: reads and writes only inside this repo; names are cleaned again here and
HTML-escaped by the page template.
"""

from __future__ import annotations

import json
import sys
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
META = ROOT / "_data" / "meta"
SNAPS = ROOT / "_meta_snapshots"
LOG = ROOT / "_data" / "patch_notes.json"
MAX_ENTRIES = 1000           # oldest entries drop off; git history keeps them all


def clean(text: object) -> str:
    return "".join(ch for ch in str(text or "") if ch.isprintable()).strip()[:80]


def placements(meta: dict) -> tuple[dict[str, int], list[str]]:
    """name → tier position (0 = top), and the tier names in order."""
    tiers = [t for t in meta.get("tiers") or [] if isinstance(t, dict)]
    where = {}
    for pos, t in enumerate(tiers):
        for item in t.get("items") or []:
            name = clean(item.get("name")) if isinstance(item, dict) else ""
            if name and name not in where:
                where[name] = pos
    return where, [clean(t.get("tier")) for t in tiers]


def leader(meta: dict) -> str:
    for t in meta.get("tiers") or []:
        items = t.get("items") or [] if isinstance(t, dict) else []
        if items and isinstance(items[0], dict):
            return clean(items[0].get("name"))
    return ""


def diff(old: dict | None, new: dict) -> list[dict]:
    """Changes from old to new, biggest news first: new #1, entries, promotions, demotions, exits."""
    if old is None:
        return [{"kind": "launch", "name": clean(new.get("title")), "text": "meta added to the site"}]
    before, _ = placements(old)
    after, names = placements(new)
    old_names = placements(old)[1]
    changes = []
    if leader(new) and leader(new) != leader(old):
        changes.append({"kind": "leader", "name": leader(new), "text": f"new #1 (was {leader(old)})"})
    for n, pos in after.items():
        if n not in before:
            changes.append({"kind": "new", "name": n, "text": f"enters {names[pos]}"})
        elif pos < before[n]:
            changes.append({"kind": "up", "name": n, "text": f"{old_names[before[n]]} → {names[pos]}"})
        elif pos > before[n]:
            changes.append({"kind": "down", "name": n, "text": f"{old_names[before[n]]} → {names[pos]}"})
    changes += [{"kind": "out", "name": n, "text": f"leaves the list (was {old_names[p]})"}
                for n, p in before.items() if n not in after]
    order = {"launch": 0, "leader": 1, "new": 2, "up": 3, "down": 4, "out": 5}
    return sorted(changes, key=lambda c: order[c["kind"]])


def run(today: str, dry_run: bool = False) -> list[dict]:
    log = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else []
    entries = []
    for path in sorted(META.glob("*.json")):
        new = json.loads(path.read_text(encoding="utf-8"))
        snap = SNAPS / path.name
        old = json.loads(snap.read_text(encoding="utf-8")) if snap.exists() else None
        changes = diff(old, new)
        if changes:
            entries.append({"date": today, "meta": path.stem, "title": clean(new.get("title")),
                            "data_as_of": clean(new.get("as_of")), "changes": changes})
        if not dry_run:
            SNAPS.mkdir(exist_ok=True)
            snap.write_text(json.dumps(new, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if entries and not dry_run:
        LOG.write_text(json.dumps((entries + log)[:MAX_ENTRIES], indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return entries


def main(argv: list[str]) -> int:
    entries = run(datetime.now(UTC).strftime("%Y-%m-%d"), "--dry-run" in argv)
    for e in entries:
        print(f"{e['date']} {e['title']}: " + "; ".join(f"{c['name']} {c['text']}" for c in e["changes"]))
    if not entries:
        print("no changes")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
