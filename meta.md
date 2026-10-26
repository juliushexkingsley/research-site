---
layout: page
title: Meta
permalink: /meta/
---

The **meta**, as in games: what's strongest right now, what most people
actually use, and where things are heading, field by field. Each page
is a tier list with its sources and an "as of" date, so you can see at
a glance where to put your time.

| Meta | What it ranks | Updates |
| --- | --- | --- |
| [AI models]({{ "/meta/ai-models/" | relative_url }}) | the strongest models, plus the best for coding, agents, value, speed | daily, automatic |
| [Programming languages]({{ "/meta/programming-languages/" | relative_url }}) | dominant, core, niche and legacy languages; the go-to language for each field; what's rising | monthly, by hand |
| [Cybersecurity]({{ "/meta/cybersecurity/" | relative_url }}) | vendors attackers exploit most (CISA KEV, last 90 days), products, ransomware links, newest exploited | daily, automatic |
| [Patch notes]({{ "/meta/patch-notes/" | relative_url }}) | every change to every meta, newest first | daily, automatic |

**How to use the metas:** the top tier is what wins *now*; the notes
say what is rising or fading. A meta tells you where the field is, not
what you must learn: pick from it by what you want to build.

## Latest patch notes

{% include patch_notes.html limit=5 %}

## AI models now

{% include tierlist.html data=site.data.meta.ai_models limit=8 %}
