import unittest

from example import evaluate_three_configurations, run_preflight


class TestPreflightEvaluationExperiment(unittest.TestCase):
    """Tests for read-only preflight, secret redaction, and 3-config evaluation."""

    SECRET = "sk-demo-secret-999"

    def test_complete_fixture_passes_and_never_prints_secret(self):
        report = run_preflight(
            ["python3", "git"],
            {"python3", "git"},
            {"env": "local", "api_key": self.SECRET},
            ["env", "api_key"],
        )
        self.assertTrue(report["passed"])
        self.assertEqual(report["failures"], [])
        self.assertEqual(report["redacted_config"]["api_key"], "[REDACTED]")
        self.assertNotIn(self.SECRET, repr(report))

    def test_missing_executable_gives_actionable_failure(self):
        report = run_preflight(
            ["python3", "cmake"],
            {"python3"},
            {"env": "local", "api_key": self.SECRET},
            ["env", "api_key"],
        )
        self.assertFalse(report["passed"])
        self.assertEqual(report["missing_executables"], ["cmake"])
        self.assertEqual(report["missing_config_fields"], [])
        self.assertIn("Missing executable 'cmake'", report["failures"][0])
        self.assertNotIn(self.SECRET, repr(report))

    def test_absent_config_field_gives_separate_actionable_failure(self):
        report = run_preflight(
            ["python3", "git"],
            {"python3", "git"},
            {"api_key": self.SECRET},
            ["env", "api_key"],
        )
        self.assertFalse(report["passed"])
        self.assertEqual(report["missing_executables"], [])
        self.assertEqual(report["missing_config_fields"], ["env"])
        self.assertIn("Missing config field 'env'", report["failures"][0])
        self.assertNotIn(self.SECRET, repr(report))

    def test_three_controlled_configurations_evaluation(self):
        rows = evaluate_three_configurations()
        self.assertEqual(len(rows), 3)
        self.assertEqual([r["name"] for r in rows], ["minimal", "standard", "extended"])
        self.assertEqual([r["checks_total"] for r in rows], [3, 5, 7])
        self.assertEqual([r["redacted_count"] for r in rows], [0, 1, 1])
        self.assertTrue(all(r["passed"] and r["correct"] for r in rows))


if __name__ == "__main__":
    unittest.main()
