# Changelog

## [Unreleased]

### Added
- `docs/SECURITY.md`: threat model, defenses, RCE paths, review table and accepted risks.

### Security
- `.gitignore` did not cover `.env`, though `AA_API_KEY` is used locally for testing: Added `.env`

## 2026-10-30

### Added
- **Privacy** section (`/privacy/`, in the menu) with verdict definitions, and its first investigation, `/privacy/smart-devices/`: are smart TVs, speakers, vacuums and cameras spying? Checks the claims in Low Level's 2026-10-29 video (Samsung "log4j" findings, LG and the "216 million" figure, DJI Romo) against FTC, Texas AG, peer-reviewed and press sources; ACR explained; opt-out results by brand (Northeastern 2026); a timeline since 2017; how to turn ACR off per brand.

## 2026-10-26

### Added
- `/meta/cybersecurity/` from `scripts/kev_meta.py`: vendors tiered by CISA KEV additions in the last 90 days, plus most exploited products, ransomware links and the newest entries; daily, automatic; 3 tests.
- **Patch notes**: `scripts/patch_notes.py` logs every meta change (new #1, entries, tier moves, exits) to `_data/patch_notes.json`; `/meta/patch-notes/`, latest notes on the front page and the Meta hub; runs daily and on pushes that edit a meta; 4 tests.
- Learn page: Engineering track.
- `/learn/`: one page for every learning path (polymath foundations by subject, finance, cybersecurity and security research, building software) with the study method, linking to the repos' checklists and `RESOURCES.md`; in the menu, the front page and the research index.

## 2026-10-25 (meta)

### Added
- **Metas**: `/meta/` hub and `/meta/ai-models/`, a tier list of the strongest AI models (SSS to C, relative to the leader) with coding, agent, value and speed rankings; the top tiers on the front page.
- `scripts/models.py` + `.github/workflows/meta.yml`: daily update from the Artificial Analysis free API (needs the `AA_API_KEY` secret); 6 tests.
- `_includes/tierlist.html`: one escaped template for every meta.
- Seed data from the public leaderboard (2026-10-25), asterisked scores left out.
- `/meta/programming-languages/`: editorial tiers (S dominant to C legacy) from TIOBE Oct 2026, Stack Overflow 2026, Octoverse 2025 and RedMonk Jan 2026, with each language's ranks shown, the go-to languages per field, and what's rising.

## [0.2.0] - 2026-10-25

### Added

- Daily briefing post, built automatically from the AI digest and KEV watch (`scripts/briefing.py`, `briefing.yml`, 5 tests).
- RSS feed (`jekyll-feed`), and a How it stays current page.

## [0.1.0] - 2026-10-25

### Added

- The site: home, research index, about, and the first post.
