
import unittest

from example import preflight


class TestPreflight(unittest.TestCase):

    def test_normal_input(self):
        result = preflight("one two three four", 3)

        self.assertEqual(
            result["retained_tokens"],
            ["one", "two", "three"]
        )
        self.assertEqual(result["removed_tokens"], 1)
        self.assertTrue(result["truncated"])

    def test_empty_input(self):
        result = preflight("", 3)

        self.assertEqual(result["retained_tokens"], [])
        self.assertEqual(result["removed_tokens"], 0)
        self.assertFalse(result["truncated"])

    def test_negative_budget(self):
        with self.assertRaises(ValueError):
            preflight("one two", -1)

    def test_zero_budget(self):
        result = preflight("one two", 0)

        self.assertEqual(result["retained_tokens"], [])
        self.assertEqual(result["removed_tokens"], 2)
        self.assertTrue(result["truncated"])


if __name__ == "__main__":
    unittest.main()
