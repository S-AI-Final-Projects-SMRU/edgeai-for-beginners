"""Read-only installation preflight report (R04-T003).

Checks explicitly listed executables and local configuration fields using
deterministic local fixtures without installing software, starting services,
or making network calls. Secret values are always redacted.
"""

from typing import Iterable, Mapping, Sequence


DEFAULT_SECRET_FIELDS = ("api_key", "azure_openai_api_key", "secret", "token")


def _is_secret_field(field: str, secret_fields: Iterable[str]) -> bool:
    lowered = field.lower()
    if lowered in {s.lower() for s in secret_fields}:
        return True
    return any(marker in lowered for marker in ("key", "secret", "token", "password"))


def run_preflight(
    required_executables: Sequence[str],
    available_executables: Iterable[str],
    config: Mapping[str, str],
    required_fields: Sequence[str],
    secret_fields: Iterable[str] = DEFAULT_SECRET_FIELDS,
) -> dict:
    """Approach A (Direct implementation): full read-only preflight report."""
    available_set = set(available_executables)

    missing_executables = [
        exe for exe in required_executables if exe not in available_set
    ]
    missing_config_fields = [
        field for field in required_fields if not str(config.get(field, "")).strip()
    ]

    failures = []
    for exe in missing_executables:
        failures.append(
            f"Missing executable '{exe}': install or add '{exe}' to PATH "
            "(read-only check; nothing installed)."
        )
    for field in missing_config_fields:
        failures.append(
            f"Missing config field '{field}': set '{field}' in local config."
        )

    redacted_config = {}
    for key, value in config.items():
        if _is_secret_field(key, secret_fields):
            redacted_config[key] = "[REDACTED]" if str(value).strip() else "[EMPTY]"
        else:
            redacted_config[key] = value

    return {
        "passed": len(failures) == 0,
        "missing_executables": missing_executables,
        "missing_config_fields": missing_config_fields,
        "failures": failures,
        "redacted_config": redacted_config,
    }


def simple_expected_pass(
    required_executables: Sequence[str],
    available_executables: Iterable[str],
    config: Mapping[str, str],
    required_fields: Sequence[str],
) -> bool:
    """Approach B (Simpler independent calculation): boolean pass/fail check."""
    exes_ok = set(required_executables).issubset(set(available_executables))
    fields_ok = all(bool(str(config.get(f, "")).strip()) for f in required_fields)
    return exes_ok and fields_ok


if __name__ == "__main__":
    req_exes = ["foundry", "python3"]
    req_fields = ["model", "base_url", "api_key"]

    scenarios = [
        (
            "Complete fixture",
            {"foundry", "python3"},
            {"model": "phi-4-mini", "base_url": "http://localhost:8000", "api_key": "sk-demo-secret-12345"},
        ),
        (
            "Missing executable",
            {"python3"},
            {"model": "phi-4-mini", "base_url": "http://localhost:8000", "api_key": "sk-demo-secret-12345"},
        ),
        (
            "Absent config field",
            {"foundry", "python3"},
            {"model": "phi-4-mini", "api_key": "sk-demo-secret-12345"},
        ),
    ]

    for name, avail, cfg in scenarios:
        direct = run_preflight(req_exes, avail, cfg, req_fields)
        simple = simple_expected_pass(req_exes, avail, cfg, req_fields)
        print(
            f"{name}: passed={direct['passed']} (simple={simple}), "
            f"failures={direct['failures']}, redacted_config={direct['redacted_config']}"
        )
