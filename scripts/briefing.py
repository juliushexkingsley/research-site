"""Daily briefing: a site post built from the day's AI digest and KEV watch in our own public repos.

    python scripts/briefing.py               write _posts/YYYY-MM-DD-daily-briefing.md (UTC date)
    python scripts/briefing.py --dry-run     print it instead

Security (docs/SECURITY.md): reads only https://raw.githubusercontent.com/jericho3110/<our repos>/;
keeps only lines of the exact shapes our own generators write (anything else is dropped); wraps the
body in a Liquid raw block so feed text can't run Jekyll template code; no AI model in the loop.
"""

from __future__ import annotations

import re
import sys
import urllib.error
import urllib.request
from datetime import UTC, datetime, timedelta
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "_posts"
RAW = "https://raw.githubusercontent.com/jericho3110"
ALLOWED_PREFIXES = (f"{RAW}/ai-research/main/", f"{RAW}/cybersecurity-research/main/")
MAX_BYTES = 2_000_000
PER_SECTION = 5
SECTIONS = [  # (heading, digest topics) in reading order
    ("AI models and agents", ["models", "agents", "coding"]),
    ("AI safety and security", ["safety", "security"]),
    ("Economy and finance", ["economy", "finance"]),
    ("Robotics", ["robotics"]),
    ("Crypto and blockchain", ["crypto"]),
    ("Countries", ["united_states", "china", "european_union", "germany", "france", "united_kingdom",
                   "russia", "japan", "south_korea", "india", "gulf", "philippines"]),  # all 12 ai-research tags
]
# exactly the line ai-research's report._line writes: date · source · [escaped title](<plain url>)
DIGEST_LINE = re.compile(r"- \d{4}-\d{2}-\d{2} · [a-z0-9\\_]{1,60} · \[(?:[^\[\]<>]|\\[\[\]<>])+\]\(<https?://[^<>\s]+>\)")
TOPIC_HEAD = re.compile(r"## ([a-z_]+) \(\d+\)")
KEV_SUMMARY = re.compile(r"(?:\d+ new entries since the previous run \(\d+ in the catalog\), \d+ AI-related\.|First run: the catalog holds \d+ entries\..*)")
KEV_AI_ROW = re.compile(r"\| \d{4}-\d{2}-\d{2} \| \[CVE-\d{4}-\d{4,}\]\(https://nvd\.nist\.gov/vuln/detail/CVE-\d{4}-\d{4,}\) \|[^<>{}]*\|")


def fetch(url: str) -> str | None:
    """Text of one file from our own repos, or None if it doesn't exist (yet)."""
    if not url.startswith(ALLOWED_PREFIXES) or urlsplit(url).scheme != "https":
        raise ValueError(f"refusing to fetch {url!r}: only our own public repos")
    req = urllib.request.Request(url, headers={"User-Agent": "research-site-briefing/0.1"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise
    if len(raw) > MAX_BYTES:
        raise ValueError("file larger than the size cap")
    return raw.decode("utf-8", errors="replace")


def digest_items(text: str) -> dict[str, list[str]]:
    """Topic → item lines, keeping only lines of the exact expected shape."""
    out: dict[str, list[str]] = {}
    topic = None
    for line in text.splitlines():
        head = TOPIC_HEAD.fullmatch(line.strip())
        if head:
            topic = head.group(1)
        elif topic and DIGEST_LINE.fullmatch(line.strip()):
            out.setdefault(topic, []).append(line.strip())
    return out


def kev_parts(text: str) -> tuple[str, list[str]]:
    summary = next((ln.strip() for ln in text.splitlines() if KEV_SUMMARY.fullmatch(ln.strip())), "")
    rows = []
    in_ai = False
    for ln in text.splitlines():
        if ln.startswith("## "):
            in_ai = ln.strip() == "## AI and ML infrastructure"
        elif in_ai and KEV_AI_ROW.fullmatch(ln.strip()):
            rows.append(ln.strip())
    return summary, rows


def build(day: str, items: dict[str, list[str]], kev: tuple[str, list[str]] | None,
          digest_url: str, kev_url: str) -> str:
    out = ["---", "layout: post", f'title: "Daily briefing: {day}"', "categories: briefing", "---", "",
           "{% raw %}", "",
           ("What's new since yesterday in AI, security, the economy and finance, from this site's "
            "automated collectors. Titles are the sources' own; follow the links before relying on any of them. "
            f"Full lists: [AI and economy digest]({digest_url}), [KEV watch]({kev_url})."), ""]
    seen: set[str] = set()
    for heading, topics in SECTIONS:
        lines = [ln for t in topics for ln in items.get(t, []) if not (ln in seen or seen.add(ln))]
        if lines:
            out += [f"## {heading}", "", *lines[:PER_SECTION], ""]
    if kev:
        summary, rows = kev
        out += ["## Exploited vulnerabilities (CISA KEV)", "", summary or "No new KEV file today.", ""]
        if rows:
            out += ["| Added | CVE | Vendor | Product | Vulnerability | Ransomware | US federal due date |",
                    "| --- | --- | --- | --- | --- | --- | --- |", *rows, ""]
    out += ["{% endraw %}", ""]
    return "\n".join(out)


def main(argv: list[str]) -> int:
    today = datetime.now(UTC).date()
    for day in (today, today - timedelta(days=1)):  # the collectors run late in the UTC day
        d = day.isoformat()
        digest_url = f"{RAW}/ai-research/main/digests/{d[:4]}/{d}.md"
        digest = fetch(digest_url)
        if digest is not None:
            break
    else:
        print("no digest for today or yesterday yet; nothing written")
        return 0
    kev_url = f"{RAW}/cybersecurity-research/main/kev-watch/{d[:4]}/{d}.md"
    kev_text = fetch(kev_url)
    text = build(d, digest_items(digest), kev_parts(kev_text) if kev_text else None,
                 digest_url.replace(RAW, "https://github.com/jericho3110").replace("/main/", "/blob/main/"),
                 kev_url.replace(RAW, "https://github.com/jericho3110").replace("/main/", "/blob/main/"))
    if "--dry-run" in argv:
        print(text)
        return 0
    POSTS.mkdir(exist_ok=True)
    path = POSTS / f"{d}-daily-briefing.md"
    path.write_text(text, encoding="utf-8")
    print(f"wrote {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
