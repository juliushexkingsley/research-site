---
layout: page
title: "Meta: AI models"
permalink: /meta/ai-models/
---

Which AI models are strongest right now, as a tier list, plus the best
picks for coding, agents, value and speed. It updates itself every day
from the [Artificial Analysis](https://artificialanalysis.ai/) free API;
data © Artificial Analysis, used with attribution.

{% include tierlist.html data=site.data.meta.ai_models lists=true %}

## How to read it

- **The score** is the Artificial Analysis Intelligence Index: one
  number combining about ten hard evaluations (reasoning, knowledge,
  coding, agentic tasks). Higher is better; the exact version is shown
  next to the source.
- **Tiers are relative:** SSS means within 4 points of the current
  leader, SS within 8, S within 15, A within 20, B within 28, C within
  35. When a new index version moves every score, the tiers still mean
  the same thing.
- **One entry per model:** many models come in effort levels (low, high,
  max); each family is shown at its best level.
- **A benchmark is not your use case.** A model two tiers lower may be
  faster, cheaper or better at your specific task: check the category
  lists, then try it.

## Sources

- Artificial Analysis: [model leaderboard](https://artificialanalysis.ai/leaderboards/models) and [Data API](https://artificialanalysis.ai/data-api)
- How this page is built: [how it works]({{ "/how-it-works/" | relative_url }})
