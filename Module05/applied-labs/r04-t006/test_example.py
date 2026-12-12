import unittest

from example import preflight, preflight_baseline, truncate_to_budget


class TestPreflightRefactorEquivalence(unittest.TestCase):
    """Tests for preflight contract and before/after refactoring equivalence."""

    def test_normal_input_truncation(self):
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

    def test_negative_budget_rejected(self):
        with self.assertRaises(ValueError):
            preflight("one two", -1)

    def test_extracted_truncate_to_budget_helper(self):
        retained, removed, truncated = truncate_to_budget(["one", "two", "three", "four"], 3)
        self.assertEqual(retained, ["one", "two", "three"])
        self.assertEqual(removed, 1)
        self.assertTrue(truncated)

    def test_before_after_equivalence_on_all_fixtures(self):
        fixtures = [
            ("one two three four", 3),
            ("one two three", 3),
            ("", 3),
            ("one two", 0),
            ("", 0),
        ]
        for text, budget in fixtures:
            self.assertEqual(
                preflight(text, budget),
                preflight_baseline(text, budget),
                f"Mismatch for fixture ({text!r}, {budget})",
            )

        with self.assertRaises(ValueError):
            preflight_baseline("one two", -1)
        with self.assertRaises(ValueError):
            preflight("one two", -1)


if __name__ == "__main__":
    unittest.main()
