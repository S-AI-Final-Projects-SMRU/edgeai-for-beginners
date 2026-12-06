import unittest

from example import preflight


class TestPreflightBoundaryCases(unittest.TestCase):
    """Tests emphasizing smallest valid, exact boundary, and invalid cases."""

    def test_smallest_valid_empty_input(self):
        result = preflight("", 3)
        self.assertEqual(result["retained_tokens"], [])
        self.assertEqual(result["removed_tokens"], 0)
        self.assertFalse(result["truncated"])

    def test_smallest_valid_single_token_at_budget_one(self):
        result = preflight("one", 1)
        self.assertEqual(result["retained_tokens"], ["one"])
        self.assertEqual(result["removed_tokens"], 0)
        self.assertFalse(result["truncated"])

    def test_exact_boundary_fits_without_truncation(self):
        # Boundary decision: len(tokens) == budget must NOT truncate.
        result = preflight("one two three", 3)
        self.assertEqual(result["retained_tokens"], ["one", "two", "three"])
        self.assertEqual(result["removed_tokens"], 0)
        self.assertFalse(result["truncated"])

    def test_one_over_boundary_truncates(self):
        # Boundary decision: len(tokens) == budget + 1 removes 1 token.
        result = preflight("one two three four", 3)
        self.assertEqual(result["retained_tokens"], ["one", "two", "three"])
        self.assertEqual(result["removed_tokens"], 1)
        self.assertTrue(result["truncated"])

    def test_zero_budget_boundary_with_tokens(self):
        result = preflight("one two", 0)
        self.assertEqual(result["retained_tokens"], [])
        self.assertEqual(result["removed_tokens"], 2)
        self.assertTrue(result["truncated"])

    def test_zero_budget_boundary_empty_input(self):
        result = preflight("", 0)
        self.assertEqual(result["retained_tokens"], [])
        self.assertEqual(result["removed_tokens"], 0)
        self.assertFalse(result["truncated"])

    def test_smallest_invalid_negative_budget(self):
        # Boundary decision: budget == -1 is the largest invalid integer budget.
        with self.assertRaises(ValueError):
            preflight("one two", -1)


if __name__ == "__main__":
    unittest.main()
