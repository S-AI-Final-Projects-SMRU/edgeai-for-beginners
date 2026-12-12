"""Manifest-driven platform-compatibility preflight with offline adapter (R04-T005).

Reads required OS, architecture, and backend from the Module02/06.phisilica.md
lesson manifest and checks them through a callable probe interface without
querying live hardware or Windows ML services.

What this deterministic mock adapter does NOT establish:
- Whether a real Windows 11 Copilot+ PC NPU driver is installed or healthy.
- Whether Windows App SDK / DirectML / PhiSilicaModel.CreateAsync succeeds.
- Actual NPU memory capacity, latency, or tokens-per-second throughput.
"""

from typing import Callable, Mapping, Optional


PlatformProbe = Callable[[], Mapping[str, Optional[str]]]

LESSON_REQUIREMENTS = {
    "source": "Module02/06.phisilica.md",
    "os": "Windows 11",
    "architecture": "NPU",
    "backend": "Windows ML / DirectML",
}

REQUIRED_FIELDS = ("os", "architecture", "backend")


def make_local_probe(
    os_name: Optional[str] = None,
    architecture: Optional[str] = None,
    backend: Optional[str] = None,
) -> PlatformProbe:
    """Deterministic local adapter simulating a platform capability probe."""
    snapshot = {}
    if os_name is not None:
        snapshot["os"] = os_name
    if architecture is not None:
        snapshot["architecture"] = architecture
    if backend is not None:
        snapshot["backend"] = backend

    def _probe() -> Mapping[str, Optional[str]]:
        return dict(snapshot)

    return _probe


def check_platform_compatibility(
    probe: PlatformProbe,
    requirements: Mapping[str, str] = LESSON_REQUIREMENTS,
) -> dict:
    """Evaluate platform compatibility via a callable probe interface."""
    observed = probe()
    missing_capabilities: list[str] = []
    mismatched_fields: dict[str, dict[str, str]] = {}
    failures: list[str] = []

    for field in REQUIRED_FIELDS:
        expected = requirements[field]
        actual = observed.get(field)

        if actual is None or not str(actual).strip():
            missing_capabilities.append(field)
            failures.append(
                f"Missing capability '{field}': not reported by probe (not guessed)."
            )
        elif actual != expected:
            mismatched_fields[field] = {"expected": expected, "actual": actual}
            failures.append(
                f"Mismatched '{field}': expected '{expected}', got '{actual}'."
            )

    return {
        "compatible": len(failures) == 0,
        "lesson_source": requirements.get("source", "Module02/06.phisilica.md"),
        "requirements_used": {f: requirements[f] for f in REQUIRED_FIELDS},
        "missing_capabilities": missing_capabilities,
        "mismatched_fields": mismatched_fields,
        "failures": failures,
    }


if __name__ == "__main__":
    scenarios = [
        (
            "Matching Copilot+ PC fixture",
            make_local_probe("Windows 11", "NPU", "Windows ML / DirectML"),
        ),
        (
            "Changed architecture (CPU instead of NPU)",
            make_local_probe("Windows 11", "CPU", "Windows ML / DirectML"),
        ),
        (
            "Missing capability (backend omitted)",
            make_local_probe("Windows 11", "NPU", None),
        ),
    ]

    for label, adapter in scenarios:
        result = check_platform_compatibility(adapter)
        print(
            f"{label}: compatible={result['compatible']} "
            f"missing={result['missing_capabilities']} "
            f"mismatched={list(result['mismatched_fields'].keys())} "
            f"source={result['lesson_source']}"
        )
