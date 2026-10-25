"""briefing.py: only expected line shapes survive; output is wrapped in a Liquid raw block; fetch is allow-listed."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import briefing as b

GOOD = "- 2026-10-24 · openai\\_news · [GPT\\-6 \\(Sol\\) is here](<https://openai.com/index/gpt-6>)"
DIGEST = f"""# AI news digest: 2026-10-25

## models (2)

{GOOD}
- 2026-10-24 · evil · [click](javascript:alert(1))
<script>alert(1)</script>
{{% include secret %}}

## finance (1)

- 2026-10-23 · fed\\_press · [Federal Reserve issues statement](<https://www.federalreserve.gov/x.htm>)
"""
KEV = """# KEV watch: 2026-10-25

3 new entries since the previous run (1759 in the catalog), 1 AI-related.

## AI and ML infrastructure

| Added | CVE | Vendor | Product | Vulnerability | Ransomware | US federal due date |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-10-25 | [CVE-2026-11111](https://nvd.nist.gov/vuln/detail/CVE-2026-11111) | BerriAI | LiteLLM | RCE |  | 2026-11-15 |
| 2026-10-25 | [CVE-2026-22222](https://evil.example/x) | X | Y | Z |  | 2026-11-15 |
"""


class Filtering(unittest.TestCase):
    def test_only_expected_digest_lines_survive(self):
        items = b.digest_items(DIGEST)
        self.assertEqual(items["models"], [GOOD])
        self.assertEqual(len(items["finance"]), 1)

    def test_kev_rows_must_link_to_nvd(self):
        summary, rows = b.kev_parts(KEV)
        self.assertTrue(summary.startswith("3 new entries"))
        self.assertEqual(len(rows), 1)
        self.assertIn("CVE-2026-11111", rows[0])


class Output(unittest.TestCase):
    def test_post_is_wrapped_in_a_raw_block_with_front_matter(self):
        text = b.build("2026-10-25", b.digest_items(DIGEST), b.kev_parts(KEV), "https://x/d", "https://x/k")
        self.assertTrue(text.startswith("---\nlayout: post\n"))
        body = text.split("{% raw %}", 1)[1]
        self.assertIn("{% endraw %}", body)
        self.assertEqual(body.count("{%"), 1)  # only the closing endraw: feed text adds no Liquid tags
        self.assertIn("## AI models and agents", text)
        self.assertIn("## Economy and finance", text)
        self.assertNotIn("<script>", text)

    def test_an_item_appears_once_across_sections(self):
        items = {"models": [GOOD], "agents": [GOOD]}
        text = b.build("2026-10-25", items, None, "u", "v")
        self.assertEqual(text.count(GOOD), 1)


class FetchGuard(unittest.TestCase):
    def test_only_our_repos(self):
        for url in ("https://raw.githubusercontent.com/someone/ai-research/main/x.md",
                    "http://raw.githubusercontent.com/jericho3110/ai-research/main/x.md",
                    "https://evil.example/jericho3110/ai-research/main/x.md"):
            with self.assertRaises(ValueError):
                b.fetch(url)


if __name__ == "__main__":
    unittest.main()
