---
layout: page
title: How it stays current
permalink: /how-it-works/
---

Three automated jobs run every morning (Philippine time), then a person
reads and writes the research notes. No AI model writes anything here on
its own.

```text
 06:17  ai-research          reads 25 news feeds (AI, economy, finance, security) → daily digest
 06:37  cybersecurity-research reads CISA's exploited-vulnerability catalog     → KEV watch
 07:07  this site             takes the best of both                           → "Daily briefing" post
```

## Follow along

- **This site's RSS feed:** [feed.xml]({{ "/feed.xml" | relative_url }}). Add it to any feed reader (Feedly, Inoreader, NetNewsWire) and every daily briefing and research post arrives there.
- **By e-mail:** an RSS-to-email service can turn the feed into a daily newsletter (planned).
- **The raw lists:** the [AI and economy digests](https://github.com/jericho3110/ai-research/tree/main/digests) and the [KEV watch](https://github.com/jericho3110/cybersecurity-research/tree/main/kev-watch).

## How it's kept safe

- Collectors read only from a fixed list of feeds, over https, respecting each site's robots.txt and a size limit.
- Every title is escaped, so a feed can't inject links, HTML or template code into these pages.
- The site's own job reads only from this author's public repositories, and keeps only lines of the exact shape those collectors write.
- No API keys or secrets are used anywhere; every automated job has the smallest permissions it needs.
- Feeds are not fact-checked automatically. The briefing points to news; the research notes are where claims are checked and sourced.
