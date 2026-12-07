# R04-T003 Verification Evidence

## Automated Unit Tests

Command:

```bash
python3 -m unittest discover -s Module08/applied-labs/r04-t003 -p "test_*.py" -v
```

Result:

- 5 tests executed
- 5 tests passed
- 0 failures
- Exit code: 0

## Fresh-Process Scenarios

| Scenario | Approach A (`run_preflight`) | Approach B (`simple_expected_pass`) | Result |
|---|---|---|---|
| Complete fixture | `passed=True`, `api_key='[REDACTED]'` | `True` | PASS |
| Missing executable (`foundry`) | `passed=False`, `missing_executables=['foundry']` | `False` | PASS |
| Absent config field (`base_url`) | `passed=False`, `missing_config_fields=['base_url']` | `False` | PASS |
| Both missing | `passed=False`, 3 separate actionable failures | `False` | PASS |

## Deliberately Incorrect Assertion Check

Ran a fresh-process assertion expecting `passed is True` when executable `foundry` is missing:

```text
AssertionError
Command exited with code 1
```

## Environment

- Operating System: macOS
- Python: Python 3.14.6
- Dependencies: Python standard library only
