import unittest
from pathlib import Path

from example import DEFAULT_DUMMY_PATH, run_worked_example, validate_model_preflight


class TestLocalModelFilePreflight(unittest.TestCase):
    """Regression and boundary tests for GGUF model-file preflight."""

    def test_worked_example_regression(self):
        # Executes the exact worked example published in Module04/02.Llamacpp.md.
        result = run_worked_example()
        self.assertEqual(
            result,
            {
                "accepted": True,
                "format": "GGUF",
                "path": "dummy_model.gguf",
                "max_context": 2048,
                "requested_context": 1024,
                "backend_invoked": False,
            },
        )

    def test_boundary_exact_max_context_accepted(self):
        manifest = {"format": "GGUF", "path": str(DEFAULT_DUMMY_PATH), "max_context": 2048}
        result = validate_model_preflight(manifest, requested_context=2048)
        self.assertTrue(result["accepted"])
        self.assertEqual(result["requested_context"], 2048)

    def test_reject_requested_context_exceeding_max_context(self):
        manifest = {"format": "GGUF", "path": str(DEFAULT_DUMMY_PATH), "max_context": 2048}
        with self.assertRaises(ValueError) as ctx:
            validate_model_preflight(manifest, requested_context=4096)
        self.assertIn("4096 exceeds manifest max_context 2048", str(ctx.exception))

    def test_missing_local_model_path_fails_without_launching(self):
        missing = Path(DEFAULT_DUMMY_PATH).parent / "does_not_exist.gguf"
        manifest = {"format": "GGUF", "path": str(missing), "max_context": 2048}
        with self.assertRaises(FileNotFoundError) as ctx:
            validate_model_preflight(manifest, requested_context=1024)
        self.assertIn("without launching backend", str(ctx.exception))

    def test_reject_non_gguf_format(self):
        manifest = {"format": "ONNX", "path": str(DEFAULT_DUMMY_PATH), "max_context": 2048}
        with self.assertRaises(ValueError):
            validate_model_preflight(manifest, requested_context=1024)

    def test_reject_non_positive_requested_context(self):
        manifest = {"format": "GGUF", "path": str(DEFAULT_DUMMY_PATH), "max_context": 2048}
        with self.assertRaises(ValueError):
            validate_model_preflight(manifest, requested_context=0)


if __name__ == "__main__":
    unittest.main()
