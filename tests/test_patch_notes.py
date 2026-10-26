import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import patch_notes as pn


def meta(*tiers):
    return {"title": "T", "as_of": "2026-10-26",
            "tiers": [{"tier": t, "items": [{"name": n} for n in names]} for t, names in tiers]}


class DiffTests(unittest.TestCase):
    def test_first_run_is_a_launch(self):
        self.assertEqual(pn.diff(None, meta(("S", ["A"])))[0]["kind"], "launch")

    def test_moves_entries_exits_and_new_leader(self):
        old = meta(("S", ["Opus", "Wonder"]), ("A", ["Grok"]), ("B", ["Old"]))
        new = meta(("S", ["Kimi", "Opus"]), ("A", ["Wonder"]), ("B", ["Grok"]))
        got = {(c["kind"], c["name"]): c["text"] for c in pn.diff(old, new)}
        self.assertEqual(got[("leader", "Kimi")], "new #1 (was Opus)")
        self.assertEqual(got[("new", "Kimi")], "enters S")
        self.assertEqual(got[("down", "Wonder")], "S → A")
        self.assertEqual(got[("down", "Grok")], "A → B")
        self.assertEqual(got[("out", "Old")], "leaves the list (was B)")
        self.assertNotIn(("up", "Opus"), got)  # same tier: no note

    def test_no_change_no_notes(self):
        m = meta(("S", ["A"]))
        self.assertEqual(pn.diff(m, m), [])

    def test_run_is_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pn.META, pn.SNAPS, pn.LOG = root / "meta", root / "snaps", root / "log.json"
            pn.META.mkdir()
            (pn.META / "x.json").write_text('{"title": "X", "tiers": [{"tier": "S", "items": [{"name": "A"}]}]}')
            self.assertEqual(len(pn.run("2026-10-26")), 1)   # launch
            self.assertEqual(pn.run("2026-10-27"), [])        # nothing changed


if __name__ == "__main__":
    unittest.main()
