import unittest

from example import preflight


class TestPreflightScenarioAssessment(unittest.TestCase):
    """Contract tests and executable checks for the 3 applied questions."""

    def test_normal_input(self):
        result = preflight("one two three four", 3)
        self.assertEqual(result["retained_tokens"], ["one", "two", "three"])
        self.assertEqual(result["removed_tokens"], 1)
        self.assertTrue(result["truncated"])

    def test_empty_input(self):
        result = preflight("", 3)
        self.assertEqual(result["retained_tokens"], [])
        self.assertEqual(result["removed_tokens"], 0)
        self.assertFalse(result["truncated"])

    def test_zero_budget(self):
        result = preflight("one two", 0)
        self.assertEqual(result["retained_tokens"], [])
        self.assertEqual(result["removed_tokens"], 2)
        self.assertTrue(result["truncated"])

    def test_negative_budget(self):
        with self.assertRaises(ValueError):
            preflight("one two", -1)

    def test_q1_predict_output(self):
        # Q1: Predict output for preflight("alpha beta gamma", 2)
        self.assertEqual(
            preflight("alpha beta gamma", 2),
            {"retained_tokens": ["alpha", "beta"], "removed_tokens": 1, "truncated": True},
        )

    def test_q2_diagnose_failure(self):
        # Q2: Diagnose why preflight("one two", -2) fails
        with self.assertRaises(ValueError) as ctx:
            preflight("one two", -2)
        self.assertEqual(str(ctx.exception), "Budget cannot be negative")

    def test_q3_choose_boundary_policy(self):
        # Q3: Boundary policy when len(tokens) == budget (exact fit -> no truncation)
        result = preflight("one two three", 3)
        self.assertEqual(result["retained_tokens"], ["one", "two", "three"])
        self.assertEqual(result["removed_tokens"], 0)
        self.assertFalse(result["truncated"])


if __name__ == "__main__":
    unittest.main()
