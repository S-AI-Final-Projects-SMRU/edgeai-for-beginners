import unittest

from example import validate_optimization_plan


class TestOptimizationStageOrdering(unittest.TestCase):
    """Tests for stage ordering, artifact provenance, and state-trace invariants."""

    def test_valid_export_quantize_benchmark_and_state_invariants(self):
        initial = ("base-model",)
        plan = [
            {"stage": "export", "input_artifact": "base-model", "output_artifact": "onnx-model"},
            {"stage": "quantize", "input_artifact": "onnx-model", "output_artifact": "int4-model"},
            {"stage": "benchmark", "input_artifact": "int4-model", "output_artifact": "bench-report"},
        ]

        result = validate_optimization_plan(plan, initial_artifacts=initial)

        self.assertTrue(result["accepted"])
        self.assertEqual(result["stages"], ["export", "quantize", "benchmark"])
        self.assertEqual(result["final_output_artifact"], "bench-report")
        self.assertEqual(len(result["trace"]), 3)

        # Invariant checks linking intermediate trace state to final output
        prev_artifacts = set(initial)
        for idx, state in enumerate(result["trace"]):
            self.assertEqual(state["step"], idx + 1)
            self.assertIn(state["input_artifact"], prev_artifacts)
            curr_artifacts = set(state["known_artifacts"])
            self.assertTrue(prev_artifacts.issubset(curr_artifacts))
            self.assertIn(state["output_artifact"], curr_artifacts)
            self.assertEqual(state["completed_stages"], result["stages"][: idx + 1])
            prev_artifacts = curr_artifacts

        last_state = result["trace"][-1]
        self.assertEqual(last_state["known_artifacts"], result["final_artifacts"])
        self.assertEqual(last_state["completed_stages"], result["stages"])
        self.assertEqual(last_state["output_artifact"], result["final_output_artifact"])

    def test_reject_benchmark_before_quantize(self):
        bad_plan = [
            {"stage": "export", "input_artifact": "base-model", "output_artifact": "onnx-model"},
            {"stage": "benchmark", "input_artifact": "onnx-model", "output_artifact": "bench-report"},
            {"stage": "quantize", "input_artifact": "onnx-model", "output_artifact": "int4-model"},
        ]
        with self.assertRaises(ValueError) as ctx:
            validate_optimization_plan(bad_plan)
        self.assertIn("'benchmark' requires 'quantize' first", str(ctx.exception))

    def test_reject_unknown_artifact_reference(self):
        bad_plan = [
            {"stage": "export", "input_artifact": "base-model", "output_artifact": "onnx-model"},
            {"stage": "quantize", "input_artifact": "missing-artifact", "output_artifact": "int4-model"},
        ]
        with self.assertRaises(ValueError) as ctx:
            validate_optimization_plan(bad_plan)
        self.assertIn("Unknown input artifact 'missing-artifact'", str(ctx.exception))

    def test_reject_empty_plan(self):
        with self.assertRaises(ValueError):
            validate_optimization_plan([])


if __name__ == "__main__":
    unittest.main()
