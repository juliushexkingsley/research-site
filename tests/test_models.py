import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import models


def m(name, by, intel, coding=None, out=None, speed=None):
    return {"name": name, "model_creator": {"name": by},
            "evaluations": {"artificial_analysis_intelligence_index": intel, "artificial_analysis_coding_index": coding},
            "pricing": {"price_1m_output_tokens": out}, "performance": {"median_output_tokens_per_second": speed}}


RESPONSE = {"data": [
    m("Opus (max)", "Lab A", 58, coding=60, out=25, speed=50),
    m("Opus (low)", "Lab A", 51, coding=50, out=25, speed=80),
    m("Wonder", "Lab B", 56, coding=55, out=10, speed=120),
    m("Spark", "Lab B", 48, out=1, speed=300),
    m("Flash", "Lab C", 41, out=0.5, speed=400),
    m("Tiny", "Lab C", 23),
    m("Ancient", "Lab D", 10),
    m("<script>alert(1)</script>\x00", "Lab E", 30),
    m("NaN model", "Lab F", float("nan")),
    m("Bogus", "Lab F", "58"),
]}


class TierTests(unittest.TestCase):
    def setUp(self):
        self.models = models.parse(RESPONSE)

    def test_bad_numbers_are_dropped(self):
        names = [x["name"] for x in self.models]
        self.assertNotIn("NaN model", names)
        self.assertNotIn("Bogus", names)

    def test_variants_collapse_to_best(self):
        fams = models.best_variants(self.models)
        self.assertEqual([f["base"] for f in fams][:2], ["Opus", "Wonder"])
        self.assertEqual(fams[0]["intelligence"], 58)

    def test_bands_are_relative_to_the_leader(self):
        t = {x["tier"]: x for x in models.tiers(self.models)}
        self.assertEqual(t["SSS"]["range"], "54+")
        self.assertEqual([i["name"] for i in t["SSS"]["items"]], ["Opus", "Wonder"])
        self.assertEqual(t["S"]["range"], "43–49")
        self.assertEqual([i["name"] for i in t["S"]["items"]], ["Spark"])
        self.assertEqual([i["name"] for i in t["C"]["items"]], ["Tiny"])
        everyone = [i["name"] for x in t.values() for i in x["items"]]
        self.assertNotIn("Ancient", everyone)  # below the last band

    def test_strings_are_cleaned(self):
        evil = next(x for x in self.models if x["by"] == "Lab E")
        self.assertNotIn("\x00", evil["name"])  # control character gone; the template escapes the HTML

    def test_categories(self):
        lists = {x["title"]: x for x in models.categories(self.models)}
        self.assertEqual(lists["Best for coding"]["items"][0]["name"], "Opus")
        self.assertEqual(lists["Fastest"]["items"][0]["name"], "Flash")      # 400 tok/s and within 20 of the top
        self.assertEqual(lists["Best value"]["items"][0]["name"], "Flash")   # 41 / $0.5
        self.assertNotIn("Tiny", [i["name"] for i in lists["Fastest"]["items"]])

    def test_build_shape(self):
        data = models.build(self.models, "4.3", "2026-10-25")
        self.assertEqual(data["source"], "Artificial Analysis Intelligence Index")
        self.assertEqual(data["count"], 7)


if __name__ == "__main__":
    unittest.main()
