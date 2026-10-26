import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import kev_meta


def v(cve, vendor, product="P", added="2026-10-20", ransom="Unknown"):
    return {"cveID": cve, "vendorProject": vendor, "product": product, "dateAdded": added,
            "knownRansomwareCampaignUse": ransom}


TODAY = date(2026, 10, 26)
CATALOG = {"catalogVersion": "2026.10.26", "vulnerabilities": (
    [v(f"CVE-2026-1{i:04d}", "Microsoft", "Windows") for i in range(8)]
    + [v(f"CVE-2026-2{i:04d}", "Cisco", "IOS", ransom="Known") for i in range(4)]
    + [v(f"CVE-2026-3{i:04d}", "Ivanti") for i in range(2)]
    + [v("CVE-2026-40000", "Oneoff")]
    + [v("CVE-2020-00001", "Old", added="2020-01-01")]                    # outside the window
    + [v("not-a-cve<script>", "Evil"), v("CVE-2026-50000", "Bad", added="yesterday"), "junk"]
)}


class KevMetaTests(unittest.TestCase):
    def test_window_and_validation(self):
        rows = kev_meta.recent(CATALOG, TODAY)
        vendors = {r["vendor"] for r in rows}
        self.assertEqual(len(rows), 15)
        self.assertNotIn("Old", vendors)
        self.assertNotIn("Evil", vendors)   # bad CVE ID
        self.assertNotIn("Bad", vendors)    # bad date

    def test_tiers_relative_to_top(self):
        t = {x["tier"]: x for x in kev_meta.tiers(kev_meta.recent(CATALOG, TODAY))}
        self.assertEqual(t["S"]["items"][0]["name"], "Microsoft")                # 8 = top
        self.assertEqual(t["S"]["items"][0]["by"], "Windows")
        self.assertEqual(t["S"]["range"], "4+")
        self.assertIn("Cisco", [i["name"] for i in t["S"]["items"]])            # 4 = half of 8
        self.assertEqual(t["A"]["range"], "3")                                   # ceil(8/3) = 3
        self.assertEqual([i["name"] for i in t["B"]["items"]], ["Ivanti"])      # 2
        everyone = [i["name"] for x in t.values() for i in x["items"]]
        self.assertNotIn("Oneoff", everyone)                                    # a single entry isn't a trend

    def test_lists(self):
        ls = {x["title"]: x for x in kev_meta.lists(kev_meta.recent(CATALOG, TODAY))}
        self.assertEqual(ls["Used by ransomware"]["items"][0]["name"], "Cisco")
        self.assertEqual(ls["Most exploited products"]["items"][0]["name"], "Microsoft Windows")


if __name__ == "__main__":
    unittest.main()
