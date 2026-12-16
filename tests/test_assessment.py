import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT / "smriti-assessment"))

from generate_log import boolean_result, license_result, build_log


class AssessmentTests(unittest.TestCase):

    def test_branch_protected(self):
        record = {
            "status": 200,
            "payload": {"protected": True}
        }
        self.assertEqual(
            boolean_result(record, "protected", True), "Passed"
        )

    def test_branch_unprotected(self):
        record = {
            "status": 200,
            "payload": {"protected": False}
        }
        self.assertEqual(
            boolean_result(record, "protected", True), "Failed"
        )

    def test_missing_evidence(self):
        record = {"status": 200, "payload": {}}
        self.assertEqual(
            boolean_result(record, "protected", True), "Unknown"
        )

    def test_api_failure(self):
        record = {"status": 403, "payload": {}}
        self.assertEqual(
            boolean_result(record, "protected", True), "Unknown"
        )

    def test_license_missing(self):
        self.assertEqual(license_result({"status": 404}), "Failed")

    def test_rate_limit(self):
        self.assertEqual(license_result({"status": 429}), "Unknown")

    def test_license_detected(self):
        record = {
            "status": 200,
            "payload": {"license": {"spdx_id": "MIT"}}
        }
        self.assertEqual(license_result(record), "Passed")

    def test_invalid_boolean(self):
        record = {
            "status": 200,
            "payload": {"protected": 1}
        }
        self.assertEqual(
            boolean_result(record, "protected", True), "Unknown"
        )

    def test_fixture_report(self):
        import json

        snapshot = json.loads(
            (ROOT / "tests/fixtures/snapshot.json").read_text()
        )
        report = build_log(snapshot)

        self.assertEqual(report["result"], "Failed")
        self.assertEqual(
            [item["result"] for item in report["evaluations"]],
            ["Passed", "Passed", "Failed", "Failed"]
        )


if __name__ == "__main__":
    unittest.main()
