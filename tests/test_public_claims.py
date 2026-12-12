import unittest
from pathlib import Path


class PublicClaimsTest(unittest.TestCase):
    def test_unverified_claims_are_absent_from_the_one_pager(self):
        page = (Path(__file__).resolve().parents[1] / "index.html").read_text(
            encoding="utf-8"
        ).lower()

        for claim in (
            "hipaa",
            "<span>works with</span>",
            "<span>compliance</span>",
            "first system for most practices",
            "no data leaving the building",
            "staff get the hour back",
            "a system you can show an auditor",
            "before you pay the balance",
        ):
            with self.subTest(claim=claim):
                self.assertNotIn(claim, page)

        self.assertIn(
            "<span>intended for</span><span>medical practices, law firms, "
            "local service businesses</span>",
            page,
        )
        self.assertIn(
            "i spent eight years in the u.s. army, most of it in the "
            "75th ranger regiment and the 101st airborne.",
            page,
        )
