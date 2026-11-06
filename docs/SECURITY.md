# Security

Public Jekyll site with a daily briefing and automated meta pages. Written on 2026-11-06 from a review of the risky code paths, which isn't a line-by-line audit.

## Threat model

| Threat | Why it matters |
| --- | --- |
| A hostile news title or API value runs on the site | Third-party text is published automatically |
| A compromised workflow alters the site | Daily jobs can commit to the repo |
| The API key leaks | `AA_API_KEY` |

## Defenses

| Defense | Where |
| --- | --- |
| Fetching is limited to our own repos and capped in size | `fetch` in `scripts/briefing.py`, `test_only_our_repos` |
| Only lines of the exact expected shape are kept | `DIGEST_LINE`, `KEV_AI_ROW`; `test_only_expected_digest_lines_survive` |
| Posts are wrapped in a Liquid `raw` block | `build`; `test_post_is_wrapped_in_a_raw_block_with_front_matter` |
| Values are escaped in templates | `_includes/tierlist.html`, `_includes/patch_notes.html` |
| Actions are pinned to commit hashes, with stated permissions | `.github/workflows/` |
| The key is a repo secret, read from the environment | `meta.yml`, `scripts/models.py` |

## Ways code could run (RCE)

The 2026-11-06 sweep found no `eval`, `exec`, `shell=True`, `os.system`, `pickle` or unsafe YAML loading in this repo. Downloaded data is handled as text or with `json.loads`, and templates never execute it.

## Review table

| Finding | Fix | Test |
| --- | --- | --- |
| `.gitignore` did not cover `.env`, though `AA_API_KEY` is used locally for testing | Added `.env` | `git check-ignore .env` run by hand |

## Accepted risks

- The workflows need `contents: write` to commit, so a compromised step could change the site. Pinned actions reduce this risk but don't remove it.

## References

Official:

- GitHub, [Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use)
- Jekyll, [Liquid](https://jekyllrb.com/docs/liquid/)

Other:

- OWASP, [SSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
- OWASP, [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)

### Further learning

- PortSwigger Web Security Academy, [Cross-site scripting](https://portswigger.net/web-security/cross-site-scripting)
