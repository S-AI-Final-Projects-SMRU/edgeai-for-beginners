"""Read-only installation preflight with 3-configuration evaluation (R04-T009).

Checks explicitly listed executables and local configuration fields using
deterministic local fixtures without installing software or contacting services.
Secret values are always redacted. Compares three controlled configurations
on check coverage (checks_total), redaction count, and correctness.
"""

from typing import Iterable, Mapping, Sequence


DEFAULT_SECRET_FIELDS = ("api_key", "secret", "token", "password")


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
    """Run a read-only preflight check and redact any secret fields."""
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
    redacted_count = 0
    for key, value in config.items():
        if _is_secret_field(key, secret_fields):
            redacted_config[key] = "[REDACTED]" if str(value).strip() else "[EMPTY]"
            redacted_count += 1
        else:
            redacted_config[key] = value

    return {
        "passed": len(failures) == 0,
        "checks_total": len(required_executables) + len(required_fields),
        "missing_executables": missing_executables,
        "missing_config_fields": missing_config_fields,
        "failures": failures,
        "redacted_config": redacted_config,
        "redacted_count": redacted_count,
    }


def evaluate_three_configurations() -> list[dict]:
    """Compare three small controlled preflight configurations."""
    configs = [
        {
            "name": "minimal",
            "req_exes": ["python3", "git"],
            "avail_exes": {"python3", "git"},
            "config": {"env": "local"},
            "req_fields": ["env"],
            "expected_passed": True,
        },
        {
            "name": "standard",
            "req_exes": ["python3", "git", "pip"],
            "avail_exes": {"python3", "git", "pip"},
            "config": {"env": "local", "api_key": "sk-demo-secret-111"},
            "req_fields": ["env", "api_key"],
            "expected_passed": True,
        },
        {
            "name": "extended",
            "req_exes": ["python3", "git", "pip", "cmake"],
            "avail_exes": {"python3", "git", "pip", "cmake"},
            "config": {"env": "local", "api_key": "sk-demo-secret-222", "model_dir": "./models"},
            "req_fields": ["env", "api_key", "model_dir"],
            "expected_passed": True,
        },
    ]

    results = []
    for item in configs:
        report = run_preflight(
            item["req_exes"],
            item["avail_exes"],
            item["config"],
            item["req_fields"],
        )
        results.append(
            {
                "name": item["name"],
                "checks_total": report["checks_total"],
                "redacted_count": report["redacted_count"],
                "passed": report["passed"],
                "correct": report["passed"] == item["expected_passed"],
            }
        )
    return results


if __name__ == "__main__":
    for row in evaluate_three_configurations():
        print(
            f"{row['name']}: checks_total={row['checks_total']} "
            f"redacted_count={row['redacted_count']} "
            f"passed={row['passed']} correct={row['correct']}"
        )
