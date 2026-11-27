import unittest

from eval_report import failures_by_field

RUN = {
    "results": [
        {"company": "A", "fields": [
            {"field": "seniority", "passed": False, "expected": "senior", "actual": "mid"},
            {"field": "minYears", "passed": True, "expected": "5", "actual": "5"},
        ]},
        {"company": "B", "fields": [
            {"field": "seniority", "passed": False, "expected": "lead", "actual": "senior"},
        ]},
    ]
}


class FailuresByFieldTest(unittest.TestCase):
    def test_groups_failed_checks_by_field(self):
        failures = failures_by_field(RUN)
        self.assertEqual(len(failures["seniority"]), 2)

    def test_ignores_passed_checks(self):
        self.assertNotIn("minYears", failures_by_field(RUN))


if __name__ == "__main__":
    unittest.main()
