# Research Site

The public site for jericho3110's research: https://jericho3110.github.io/research-site/

Built by GitHub Pages with Jekyll and the `minima` theme: there is nothing to build locally.

| File | What it is |
| --- | --- |
| `_config.yml` | site title, theme, base URL, menu |
| `index.md`, `research.md`, `about.md` | the pages |
| `_posts/YYYY-MM-DD-title.md` | blog posts (front matter: `layout: post`, `title`, `date`) |

## Automation

Every day at 07:07 Philippine time, [`.github/workflows/briefing.yml`](.github/workflows/briefing.yml)
runs `scripts/briefing.py`: it reads the day's digest from
[ai-research](https://github.com/jericho3110/ai-research) and the KEV watch from
[cybersecurity-research](https://github.com/jericho3110/cybersecurity-research),
writes `_posts/YYYY-MM-DD-daily-briefing.md`, commits it, and asks GitHub
Pages to rebuild (a push made by the workflow's own token doesn't trigger
a Pages build by itself). `jekyll-feed` publishes every post at
`/feed.xml`.

```text
python scripts/briefing.py --dry-run     # print today's briefing
python -m unittest discover -s tests     # 5 tests, no network
```

Security: the script fetches only `raw.githubusercontent.com/jericho3110/{ai-research,cybersecurity-research}/main/`,
keeps only lines matching the exact shapes those repos' generators write,
caps downloads at 2 MB, and wraps the post body in `{% raw %}` so text from
a feed can never run Liquid template code. No AI model, no secrets. The
workflow has `contents: write` and `pages: write` only, with actions
pinned to commit SHAs.

How to read, share or extend the updates: [docs/STAYING_CURRENT.md](docs/STAYING_CURRENT.md).

## Writing a post

1. Add `_posts/YYYY-MM-DD-short-title.md` with the front matter above.
2. Link to the repo that holds the full research and its sources.
3. Commit and push; Pages rebuilds in about a minute.

## References

- GitHub: [About GitHub Pages and Jekyll](https://docs.github.com/en/pages/setting-up-a-github-pages-site-with-jekyll/about-github-pages-and-jekyll)
- Jekyll: [Posts](https://jekyllrb.com/docs/posts/)
- [minima theme](https://github.com/jekyll/minima)
