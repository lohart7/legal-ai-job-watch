"""Synthetic fixtures. The .invalid addresses never point to real jobs."""
import unittest
from dataclasses import replace
from datetime import date, timedelta

from watch import Evidence, decide, render

DAY = date(2026, 6, 10)
BASE = Evidence(
    employer="Paper Kite Labs", title="Contract Review Evaluator",
    kind="Contract", url="https://paperkite.invalid/jobs/42",
    rationale="Review model answers against contract clauses and write scoring rubrics.",
    pay="$80–95/hour", schedule="Weekly deadlines. Meeting hours unknown.",
    credentials="Legal experience required. License preferred.",
    employer_source=True, checked=DAY, accepting=True, remote=True,
    eligible=True, strong_fit=True, posted=DAY - timedelta(days=2),
)
FULL_TIME = replace(
    BASE, employer="Inkstone Systems", title="Legal Product Analyst",
    kind="Full-time", url="https://inkstone.invalid/jobs/15",
    pay="Undisclosed", schedule="40 hours. Daily team call at 10 a.m. ET.",
    rationale="Translate contract review steps into product acceptance tests.",
    credentials="No license requirement listed.",
)
CASES = [
    ("new contract", BASE, "ALERT"),
    ("fixed schedule and unknown pay", FULL_TIME, "ALERT"),
    ("aggregator only", replace(BASE, employer_source=False), "REVIEW"),
    ("missing URL", replace(BASE, url=""), "REVIEW"),
    ("yesterday's check", replace(BASE, checked=DAY - timedelta(days=1)), "REVIEW"),
    ("closed", replace(BASE, accepting=False), "SKIP"),
    ("missing application evidence", replace(BASE, accepting=None), "REVIEW"),
    ("hybrid", replace(BASE, remote=False), "SKIP"),
    ("conflicting location evidence", replace(BASE, remote=None), "REVIEW"),
    ("ineligible region", replace(BASE, eligible=False), "SKIP"),
    ("unclear mandatory credential", replace(BASE, eligible=None), "REVIEW"),
    ("weak match", replace(BASE, strong_fit=False), "SKIP"),
    ("unsupported match", replace(BASE, rationale=""), "REVIEW"),
    ("undated", replace(BASE, posted=None), "REVIEW"),
    ("future date", replace(BASE, posted=DAY + timedelta(days=1)), "REVIEW"),
    ("seven days", replace(BASE, posted=DAY - timedelta(days=7)), "ALERT"),
    ("eight days", replace(BASE, posted=DAY - timedelta(days=8)), "SKIP"),
    ("older standout", replace(BASE, posted=DAY - timedelta(days=9), exceptional=True), "ALERT"),
    ("unchanged repeat", replace(BASE, seen=True), "SKIP"),
    ("updated pay", replace(BASE, seen=True, change="Pay range added"), "ALERT"),
    ("update still closed", replace(BASE, seen=True, change="Pay added", accepting=False), "SKIP"),
]


class PolicyTests(unittest.TestCase):
    def test_decisions_and_silence(self):
        for label, job, expected in CASES:
            with self.subTest(label=label):
                self.assertEqual(decide(job, DAY)[0], expected)
                self.assertEqual(bool(render(job, DAY)), expected == "ALERT")

    def test_unknowns_and_changes_survive(self):
        self.assertIn("Undisclosed", render(FULL_TIME, DAY))
        self.assertIn("Meeting hours unknown", render(BASE, DAY))
        updated = replace(BASE, seen=True, change="Pay range added")
        self.assertIn("Change: Pay range added", render(updated, DAY))

    def test_empty_run(self):
        jobs = [replace(BASE, accepting=False), replace(BASE, seen=True)]
        self.assertEqual("".join(render(job, DAY) for job in jobs), "")


if __name__ == "__main__":
    for item in [BASE, FULL_TIME]:
        print(render(item, DAY), end="\n\n")
