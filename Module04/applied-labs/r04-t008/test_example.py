import unittest

from example import run_with_recovery, validate_stage_plan


class TestOliveStageOrderingRecovery(unittest.TestCase):
    """Tests for stage ordering, rejection rules, and failure recovery."""

    def test_valid_export_quantize_benchmark_accepted(self):
        plan = [
            {"stage": "export", "input_artifact": "base-model", "output_artifact": "onnx-model"},
            {"stage": "quantize", "input_artifact": "onnx-model", "output_artifact": "int4-model"},
            {"stage": "benchmark", "input_artifact": "int4-model", "output_artifact": "bench-report"},
        ]
        result = validate_stage_plan(plan)
        self.assertTrue(result["accepted"])
        self.assertEqual(result["stages"], ["export", "quantize", "benchmark"])

    def test_benchmark_before_quantize_rejected(self):
        bad_plan = [
            {"stage": "export", "input_artifact": "base-model", "output_artifact": "onnx-model"},
            {"stage": "benchmark", "input_artifact": "onnx-model", "output_artifact": "bench-report"},
            {"stage": "quantize", "input_artifact": "onnx-model", "output_artifact": "int4-model"},
        ]
        with self.assertRaises(ValueError) as ctx:
            validate_stage_plan(bad_plan)
        self.assertIn("'benchmark' requires 'quantize' first", str(ctx.exception))

    def test_unknown_artifact_reference_rejected(self):
        bad_plan = [
            {"stage": "export", "input_artifact": "base-model", "output_artifact": "onnx-model"},
            {"stage": "quantize", "input_artifact": "unknown-artifact", "output_artifact": "int4-model"},
        ]
        with self.assertRaises(ValueError) as ctx:
            validate_stage_plan(bad_plan)
        self.assertIn("Unknown or missing input artifact 'unknown-artifact'", str(ctx.exception))

    def test_failure_and_recovery_on_next_valid_plan(self):
        invalid_plan = [
            {"stage": "export", "input_artifact": "base-model", "output_artifact": "onnx-model"},
            {"stage": "quantize", "input_artifact": "missing-onnx", "output_artifact": "int4-model"},
        ]
        valid_plan = [
            {"stage": "export", "input_artifact": "base-model", "output_artifact": "onnx-model"},
            {"stage": "quantize", "input_artifact": "onnx-model", "output_artifact": "int4-model"},
            {"stage": "benchmark", "input_artifact": "int4-model", "output_artifact": "bench-report"},
        ]

        outcomes = run_with_recovery([invalid_plan, valid_plan])
        self.assertEqual(len(outcomes), 2)
        self.assertFalse(outcomes[0]["accepted"])
        self.assertIn("missing-onnx", outcomes[0]["error"])
        self.assertTrue(outcomes[1]["accepted"])
        self.assertEqual(outcomes[1]["stages"], ["export", "quantize", "benchmark"])


if __name__ == "__main__":
    unittest.main()
