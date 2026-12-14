"""Optimization-stage ordering validator with failure & recovery (R04-T008).

Validates a simulated Microsoft Olive-style optimization plan where `export`
precedes `quantize` and `quantize` precedes `benchmark`, recording input/output
artifact IDs and demonstrating isolated failure recovery on the next valid plan.
"""

from typing import Iterable, Mapping, Sequence


REQUIRED_PREDECESSOR = {
    "export": None,
    "quantize": "export",
    "benchmark": "quantize",
}


def validate_stage_plan(
    plan: Sequence[Mapping[str, str]],
    initial_artifacts: Iterable[str] = ("base-model",),
) -> dict:
    """Validate stage ordering and artifact provenance before execution."""
    if not plan:
        raise ValueError("Optimization plan cannot be empty")

    known_artifacts = set(initial_artifacts)
    completed_stages: list[str] = []
    stage_records: list[dict] = []

    for idx, step in enumerate(plan, start=1):
        stage = step.get("stage", "")
        input_id = step.get("input_artifact", "")
        output_id = step.get("output_artifact", "")

        if stage not in REQUIRED_PREDECESSOR:
            raise ValueError(f"Unknown stage '{stage}' at step {idx}")

        predecessor = REQUIRED_PREDECESSOR[stage]
        if predecessor is not None and predecessor not in completed_stages:
            raise ValueError(
                f"Invalid stage order at step {idx}: "
                f"'{stage}' requires '{predecessor}' first"
            )

        if not input_id or input_id not in known_artifacts:
            raise ValueError(
                f"Unknown or missing input artifact '{input_id}' at step {idx} ('{stage}')"
            )

        if not output_id or output_id in known_artifacts:
            raise ValueError(
                f"Invalid or duplicate output artifact '{output_id}' at step {idx}"
            )

        completed_stages.append(stage)
        known_artifacts.add(output_id)
        stage_records.append(
            {
                "step": idx,
                "stage": stage,
                "input_artifact": input_id,
                "output_artifact": output_id,
            }
        )

    return {
        "accepted": True,
        "stages": completed_stages,
        "records": stage_records,
        "final_artifacts": sorted(known_artifacts),
    }


def run_with_recovery(
    plans: Sequence[Sequence[Mapping[str, str]]],
    initial_artifacts: Iterable[str] = ("base-model",),
) -> list[dict]:
    """Evaluate plans in sequence, isolating errors and recovering on valid plans."""
    outcomes: list[dict] = []
    for plan in plans:
        try:
            result = validate_stage_plan(plan, initial_artifacts=initial_artifacts)
            outcomes.append(result)
        except ValueError as exc:
            outcomes.append({"accepted": False, "error": str(exc)})
    return outcomes


if __name__ == "__main__":
    invalid_missing_artifact_plan = [
        {"stage": "export", "input_artifact": "base-model", "output_artifact": "onnx-model"},
        {"stage": "quantize", "input_artifact": "missing-onnx", "output_artifact": "int4-model"},
    ]
    valid_recovery_plan = [
        {"stage": "export", "input_artifact": "base-model", "output_artifact": "onnx-model"},
        {"stage": "quantize", "input_artifact": "onnx-model", "output_artifact": "int4-model"},
        {"stage": "benchmark", "input_artifact": "int4-model", "output_artifact": "bench-report"},
    ]

    outcomes = run_with_recovery([invalid_missing_artifact_plan, valid_recovery_plan])
    print(f"Plan 1 (invalid/missing artifact): accepted={outcomes[0]['accepted']} error={outcomes[0]['error']}")
    print(f"Plan 2 (recovery valid plan): accepted={outcomes[1]['accepted']} stages={outcomes[1]['stages']}")
