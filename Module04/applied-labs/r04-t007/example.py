"""Local GGUF model-file preflight validator (R04-T007).

Validates model format, local path existence, manifest max_context, and
requested context before invoking any backend. Uses a tiny dummy file
fixture rather than real model weights.
"""

from pathlib import Path
from typing import Mapping


DEFAULT_DUMMY_PATH = Path(__file__).resolve().parent / "fixtures" / "dummy_model.gguf"


def validate_model_preflight(manifest: Mapping[str, object], requested_context: int) -> dict:
    """Validate manifest format, local path, and context compatibility."""
    model_format = str(manifest.get("format", "")).upper()
    if model_format != "GGUF":
        raise ValueError(f"Unsupported model format '{model_format}': expected 'GGUF'")

    raw_path = manifest.get("path")
    if not raw_path:
        raise ValueError("Manifest 'path' is required")
    model_path = Path(str(raw_path))
    if not model_path.is_file():
        raise FileNotFoundError(
            f"Missing local model path '{model_path}': preflight failed without launching backend"
        )

    max_context = manifest.get("max_context")
    if not isinstance(max_context, int) or isinstance(max_context, bool) or max_context <= 0:
        raise ValueError(f"Invalid manifest max_context: {max_context!r}")

    if not isinstance(requested_context, int) or isinstance(requested_context, bool) or requested_context <= 0:
        raise ValueError(f"Invalid requested_context: {requested_context!r}")

    if requested_context > max_context:
        raise ValueError(
            f"Requested context {requested_context} exceeds manifest max_context {max_context}"
        )

    return {
        "accepted": True,
        "format": model_format,
        "path": model_path.name,
        "max_context": max_context,
        "requested_context": requested_context,
        "backend_invoked": False,
    }


def run_worked_example() -> dict:
    """Execute the exact worked example published in Module04/02.Llamacpp.md."""
    manifest = {
        "format": "GGUF",
        "path": str(DEFAULT_DUMMY_PATH),
        "max_context": 2048,
    }
    return validate_model_preflight(manifest, requested_context=1024)


if __name__ == "__main__":
    accepted_result = run_worked_example()
    print(f"Accepted (1024 <= 2048): {accepted_result}")

    try:
        validate_model_preflight(
            {"format": "GGUF", "path": str(DEFAULT_DUMMY_PATH), "max_context": 2048},
            requested_context=4096,
        )
    except ValueError as exc:
        print(f"Rejected (4096 > 2048): ValueError: {exc}")

    try:
        validate_model_preflight(
            {"format": "GGUF", "path": "nonexistent_model.gguf", "max_context": 2048},
            requested_context=1024,
        )
    except FileNotFoundError as exc:
        print(f"Rejected (missing path): FileNotFoundError: {exc}")
