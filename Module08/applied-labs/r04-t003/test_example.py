import unittest

from example import run_preflight, simple_expected_pass


class TestInstallationPreflight(unittest.TestCase):
    """Tests for read-only preflight, secret redaction, and two-approach comparison."""

    REQ_EXES = ["foundry", "python3"]
    REQ_FIELDS = ["model", "base_url", "api_key"]
    SECRET_VALUE = "sk-demo-secret-98765"

    def test_complete_fixture_passes_and_redacts_secret(self):
        cfg = {
            "model": "phi-4-mini",
            "base_url": "http://localhost:8000",
            "api_key": self.SECRET_VALUE,
        }
        report = run_preflight(self.REQ_EXES, {"foundry", "python3"}, cfg, self.REQ_FIELDS)

        self.assertTrue(report["passed"])
        self.assertEqual(report["failures"], [])
        self.assertEqual(report["redacted_config"]["api_key"], "[REDACTED]")
        self.assertNotIn(self.SECRET_VALUE, repr(report))

    def test_missing_executable_gives_actionable_failure(self):
        cfg = {
            "model": "phi-4-mini",
            "base_url": "http://localhost:8000",
            "api_key": self.SECRET_VALUE,
        }
        report = run_preflight(self.REQ_EXES, {"python3"}, cfg, self.REQ_FIELDS)

        self.assertFalse(report["passed"])
        self.assertEqual(report["missing_executables"], ["foundry"])
        self.assertEqual(report["missing_config_fields"], [])
        self.assertEqual(len(report["failures"]), 1)
        self.assertIn("Missing executable 'foundry'", report["failures"][0])
        self.assertNotIn(self.SECRET_VALUE, repr(report))

    def test_absent_config_field_gives_separate_actionable_failure(self):
        cfg = {
            "model": "phi-4-mini",
            "api_key": self.SECRET_VALUE,
        }
        report = run_preflight(self.REQ_EXES, {"foundry", "python3"}, cfg, self.REQ_FIELDS)

        self.assertFalse(report["passed"])
        self.assertEqual(report["missing_executables"], [])
        self.assertEqual(report["missing_config_fields"], ["base_url"])
        self.assertEqual(len(report["failures"]), 1)
        self.assertIn("Missing config field 'base_url'", report["failures"][0])
        self.assertNotIn(self.SECRET_VALUE, repr(report))

    def test_both_missing_give_separate_failures(self):
        cfg = {"model": "phi-4-mini"}
        report = run_preflight(self.REQ_EXES, {"python3"}, cfg, self.REQ_FIELDS)

        self.assertFalse(report["passed"])
        self.assertEqual(report["missing_executables"], ["foundry"])
        self.assertEqual(report["missing_config_fields"], ["base_url", "api_key"])
        self.assertEqual(len(report["failures"]), 3)

    def test_compare_direct_implementation_against_simple_and_expected_table(self):
        # Expected-result table on identical inputs:
        # (name, available_exes, config, expected_pass, expected_missing_exes, expected_missing_fields)
        cases = [
            (
                "complete",
                {"foundry", "python3"},
                {"model": "phi-4-mini", "base_url": "http://localhost:8000", "api_key": self.SECRET_VALUE},
                True,
                [],
                [],
            ),
            (
                "missing_exe",
                {"python3"},
                {"model": "phi-4-mini", "base_url": "http://localhost:8000", "api_key": self.SECRET_VALUE},
                False,
                ["foundry"],
                [],
            ),
            (
                "missing_field",
                {"foundry", "python3"},
                {"model": "phi-4-mini", "api_key": self.SECRET_VALUE},
                False,
                [],
                ["base_url"],
            ),
        ]

        for _, avail, cfg, exp_pass, exp_exes, exp_fields in cases:
            direct = run_preflight(self.REQ_EXES, avail, cfg, self.REQ_FIELDS)
            simple = simple_expected_pass(self.REQ_EXES, avail, cfg, self.REQ_FIELDS)

            self.assertEqual(direct["passed"], simple)
            self.assertEqual(direct["passed"], exp_pass)
            self.assertEqual(direct["missing_executables"], exp_exes)
            self.assertEqual(direct["missing_config_fields"], exp_fields)


if __name__ == "__main__":
    unittest.main()
