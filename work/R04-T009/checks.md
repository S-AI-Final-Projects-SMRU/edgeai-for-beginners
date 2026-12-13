# R04-T009 Verification Evidence

## Automated Unit Tests

Command:

```bash
python3 -m unittest discover -s Module01/applied-labs/r04-t009 -p "test_*.py" -v
```

Result:

- 4 tests executed
- 4 tests passed
- 0 failures
- Exit code: 0

## Fresh-Process Scenarios

| Scenario | Result |
|---|---|
| Complete fixture + secret redaction | PASS (`passed=True`, `api_key='[REDACTED]'`) |
| Missing executable (`cmake`) | PASS (`passed=False`, `missing_executables=['cmake']`) |
| Absent config field (`env`) | PASS (`passed=False`, `missing_config_fields=['env']`) |
| 3 controlled configurations (`minimal`, `standard`, `extended`) | PASS (`checks_total=[3, 5, 7]`, `correct=True`) |

## Deliberately Incorrect Assertion Check

Command (run from repository root):

```bash
python3 -c "import sys; sys.path.insert(0, 'Module01/applied-labs/r04-t009'); from example import run_preflight; r = run_preflight(['python3', 'cmake'], {'python3'}, {'env': 'local'}, ['env']); assert r['passed'] is True"
```

Real output (exit code `1`):

```text
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys; sys.path.insert(0, 'Module01/applied-labs/r04-t009'); from example import run_preflight; r = run_preflight(['python3', 'cmake'], {'python3'}, {'env': 'local'}, ['env']); assert r['passed'] is True
                                                                                                                                                                                                 ^^^^^^^^^^^^^^^^^^^
AssertionError
```

## Environment

- Operating System: macOS
- Python: Python 3.14.6
- Dependencies: Python standard library only
