"""Optimization-stage ordering validator with state trace (R04-T004).

Validates a simulated optimization plan where `export` precedes `quantize`
and `quantize` precedes `benchmark`, tracking input/output artifact IDs and
recording the intermediate state after every step.
"""

from typing import Iterable, Mapping, Sequence


REQUIRED_PREDECESSOR = {
    "export": None,
    "quantize": "export",
    "benchmark": "quantize",
}


def validate_optimization_plan(
    plan: Sequence[Mapping[str, str]],
    initial_artifacts: Iterable[str] = ("base-model",),
) -> dict:
    """Validate stage ordering and artifact provenance, recording state trace."""
    if not plan:
        raise ValueError("Optimization plan cannot be empty")

    known_artifacts = set(initial_artifacts)
    completed_stages: list[str] = []
    trace: list[dict] = []

    for step_index, step in enumerate(plan, start=1):
        stage = step["stage"]
        input_id = step["input_artifact"]
        output_id = step["output_artifact"]

        if stage not in REQUIRED_PREDECESSOR:
            raise ValueError(f"Unknown stage '{stage}' at step {step_index}")

        predecessor = REQUIRED_PREDECESSOR[stage]
        if predecessor is not None and predecessor not in completed_stages:
            raise ValueError(
                f"Invalid stage order at step {step_index}: "
                f"'{stage}' requires '{predecessor}' first"
            )

        if input_id not in known_artifacts:
            raise ValueError(
                f"Unknown input artifact '{input_id}' at step {step_index} ('{stage}')"
            )

        if not output_id or output_id in known_artifacts:
            raise ValueError(
                f"Invalid or duplicate output artifact '{output_id}' at step {step_index}"
            )

        completed_stages.append(stage)
        known_artifacts.add(output_id)

        trace.append(
            {
                "step": step_index,
                "stage": stage,
                "input_artifact": input_id,
                "output_artifact": output_id,
                "completed_stages": list(completed_stages),
                "known_artifacts": sorted(known_artifacts),
            }
        )

    return {
        "accepted": True,
        "stages": list(completed_stages),
        "final_artifacts": sorted(known_artifacts),
        "final_output_artifact": trace[-1]["output_artifact"],
        "trace": trace,
    }


if __name__ == "__main__":
    valid_plan = [
        {"stage": "export", "input_artifact": "base-model", "output_artifact": "onnx-model"},
        {"stage": "quantize", "input_artifact": "onnx-model", "output_artifact": "int4-model"},
        {"stage": "benchmark", "input_artifact": "int4-model", "output_artifact": "bench-report"},
    ]

    result = validate_optimization_plan(valid_plan)
    print(
        f"Accepted={result['accepted']} stages={result['stages']} "
        f"final_output={result['final_output_artifact']}"
    )
    for entry in result["trace"]:
        print(
            f"  Step {entry['step']} ({entry['stage']}): "
            f"{entry['input_artifact']} -> {entry['output_artifact']} | "
            f"known={entry['known_artifacts']}"
        )
