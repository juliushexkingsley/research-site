---
layout: page
title: "Meta: cybersecurity"
permalink: /meta/cybersecurity/
---

What attackers are exploiting right now: vendors ranked by how many of
their vulnerabilities CISA confirmed exploited in the wild in the last
90 days. Updated every day, automatically, from CISA's Known Exploited
Vulnerabilities (KEV) catalog (public US government data).

{% include tierlist.html data=site.data.meta.cybersecurity lists=true %}

## How to read it

- **A KEV entry is proof of real attacks**, not a theoretical bug: CISA
  adds a vulnerability only with evidence it is being exploited.
- **Big vendors rank high partly because they're everywhere.** A high
  tier means "patch these first", not "this vendor is careless".
- **For a defender:** the S tier is the patch-first list. **For a
  researcher:** it shows which software attackers find worth the effort,
  and where the next bugs are likely to be found.
- Deep dives into notable incidents:
  [threat intel](https://github.com/jericho3110/cybersecurity-research/blob/main/threat-intel/README.md);
  each day's new entries: the
  [KEV watch](https://github.com/jericho3110/cybersecurity-research/blob/main/kev-watch/README.md).

## Sources

- CISA: [Known Exploited Vulnerabilities catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) (data feed: `known_exploited_vulnerabilities.json`)
- NVD: [National Vulnerability Database](https://nvd.nist.gov/) for each CVE's details
