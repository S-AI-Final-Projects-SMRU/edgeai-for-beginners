import unittest

from example import (
    LESSON_REQUIREMENTS,
    check_platform_compatibility,
    make_local_probe,
)


class TestPlatformCompatibilityPreflight(unittest.TestCase):
    """Tests for manifest-driven platform checks and deterministic probe adapter."""

    def test_matching_fixture_passes_and_records_lesson_requirement(self):
        probe = make_local_probe("Windows 11", "NPU", "Windows ML / DirectML")
        result = check_platform_compatibility(probe)

        self.assertTrue(result["compatible"])
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["missing_capabilities"], [])
        self.assertEqual(result["mismatched_fields"], {})
        self.assertEqual(result["lesson_source"], "Module02/06.phisilica.md")
        self.assertEqual(
            result["requirements_used"],
            {
                "os": LESSON_REQUIREMENTS["os"],
                "architecture": LESSON_REQUIREMENTS["architecture"],
                "backend": LESSON_REQUIREMENTS["backend"],
            },
        )

    def test_changed_architecture_fails_with_mismatched_field(self):
        probe = make_local_probe("Windows 11", "CPU", "Windows ML / DirectML")
        result = check_platform_compatibility(probe)

        self.assertFalse(result["compatible"])
        self.assertEqual(result["missing_capabilities"], [])
        self.assertEqual(
            result["mismatched_fields"],
            {"architecture": {"expected": "NPU", "actual": "CPU"}},
        )
        self.assertIn("Mismatched 'architecture'", result["failures"][0])

    def test_missing_capability_is_reported_rather_than_guessed(self):
        probe = make_local_probe("Windows 11", "NPU", None)
        result = check_platform_compatibility(probe)

        self.assertFalse(result["compatible"])
        self.assertEqual(result["missing_capabilities"], ["backend"])
        self.assertEqual(result["mismatched_fields"], {})
        self.assertIn("Missing capability 'backend'", result["failures"][0])

    def test_custom_callable_adapter_independence(self):
        # Proves checker depends only on the callable interface, not host OS/hardware.
        def custom_probe():
            return {"os": "macOS", "architecture": "NPU"}

        result = check_platform_compatibility(custom_probe)
        self.assertFalse(result["compatible"])
        self.assertEqual(result["missing_capabilities"], ["backend"])
        self.assertIn("os", result["mismatched_fields"])


if __name__ == "__main__":
    unittest.main()
