# Staying current: options and the choice

How to keep up with AI, cybersecurity, and economy and finance every day,
and how to share it, without opening a security hole. Written 2026-10-25.

## What runs today

| When (PH time) | Job | Output |
| --- | --- | --- |
| 06:17 | ai-research collector (25 feeds: AI, economy, finance, security) | daily digest |
| 06:37 | cybersecurity-research KEV watch | exploited vulnerabilities, AI first |
| 07:07 | this site | "Daily briefing" post + RSS feed (`/feed.xml`) |

## Ways to read and share it

| Option | Effort | Cost | Security notes | Verdict |
| --- | --- | --- | --- | --- |
| **RSS reader** (Feedly, Inoreader) on `/feed.xml` | none | free | read-only | **use now** |
| **RSS-to-email newsletter** (e.g. Buttondown, Follow.it) | set up once | free tiers exist | the service holds subscribers' e-mails: use 2FA; send only the public feed | **recommended next** for a daily e-mail |
| **Substack** | write each issue by hand | free | no automatic import of a feed into issues; good for weekly hand-written essays | later, for weekly analysis |
| **NotebookLM** (Google) | add the briefing and notes as sources | free | your sources go to Google; only add public material | good for *learning*: ask questions, make an audio overview to listen to |
| **AI-written summaries in the pipeline** (e.g. Claude API in the Action) | a script + an API key | pay per use | feed text becomes model input: **prompt injection** risk; an API key in CI secrets; summaries can be wrong | not yet: if added, an AI drafts and a human approves before publishing |

## Why no AI in the automatic pipeline (for now)

The collectors read text written by strangers. Today that text is only
escaped and listed, so a malicious title can at worst be a misleading
title. Sending it to an AI model that writes the briefing would let a
crafted headline steer what gets published (indirect prompt injection,
see [cybersecurity-research AI track](https://github.com/jericho3110/cybersecurity-research/blob/main/ai-security/README.md)).
If AI summaries are added later: separate job, no tools, output treated as
untrusted, a human approves before it goes live.

## References

- GitHub: [About GitHub Pages and Jekyll](https://docs.github.com/en/pages/setting-up-a-github-pages-site-with-jekyll/about-github-pages-and-jekyll)
- [jekyll-feed](https://github.com/jekyll/jekyll-feed)
- OWASP: [Top 10 for LLM Applications 2025](https://genai.owasp.org/llm-top-10/) (LLM01 prompt injection)
- Google: [NotebookLM](https://notebooklm.google/)
- [Buttondown](https://buttondown.com/) (one RSS-to-email newsletter service among several)
