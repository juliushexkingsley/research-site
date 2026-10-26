---
layout: page
title: "Meta: programming languages"
permalink: /meta/programming-languages/
---

Which languages dominate, which are the standard for each kind of work,
and which are rising. Reviewed monthly by hand from four public rankings
(no single source is enough: each measures something different).

{% include tierlist.html data=site.data.meta.programming_languages lists=true %}

## How to read it

| Source | Measures | Bias |
| --- | --- | --- |
| [TIOBE](https://www.tiobe.com/tiobe-index/) (T) | search-engine hits for "X programming" | favours old, widely taught languages (C, Visual Basic); added Mandarin search terms in October 2026, which lifted Python |
| [Stack Overflow survey](https://survey.stackoverflow.co/2026/technology) (SO) | what about 14,000 developers used in the past year | counts web and scripting tools; skews to Stack Overflow's audience |
| [GitHub Octoverse](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/) | contributors to repositories on GitHub | open source and new projects; the 2025 edition is the latest |
| [RedMonk](https://redmonk.com/sogrady/2026/04/14/language-rankings-1-26/) | GitHub code plus Stack Overflow discussion | very stable; January 2026 edition: JavaScript, Python, Java, then PHP and C# |

**The meta in one line:** Python and TypeScript/JavaScript cover most
new work; SQL and a shell go with everything; C, C++, Go and Rust run
the systems underneath. AI coding assistants push this further: they
work best in popular, typed languages, one reason GitHub gives for
TypeScript's rise.

## What this means for a security researcher

Python first (tools, automation, AI). Then **C**, because the bugs
security researchers find live in C and C++ code (see the
[October 2026 incidents](https://github.com/jericho3110/cybersecurity-research/blob/main/threat-intel/2026-10-late-october-incidents.md)).
Add Bash and PowerShell for systems, enough JavaScript and PHP to read
web code, then Go or Rust. Assembly comes with reverse engineering.

## Sources

- TIOBE: [TIOBE Index, October 2026](https://www.tiobe.com/tiobe-index/)
- Stack Overflow: [2026 Developer Survey, languages](https://survey.stackoverflow.co/2026/technology/data/languages)
- GitHub: [Octoverse 2025](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/)
- RedMonk: [Language rankings, January 2026](https://redmonk.com/sogrady/2026/04/14/language-rankings-1-26/)
- TechRepublic: [TIOBE October 2026](https://www.techrepublic.com/article/news-tiobe-index-language-rankings/) (the methodology change)
