# R04-T005 Verification Evidence

## Automated Unit Tests

Command:

```bash
python3 -m unittest discover -s Module02/applied-labs/r04-t005 -p "test_*.py" -v
```

Result:

- 4 tests executed
- 4 tests passed
- 0 failures
- Exit code: 0

## Fresh-Process Scenarios

| Scenario | Result |
|---|---|
| Matching Copilot+ PC fixture (`Windows 11`, `NPU`, `Windows ML / DirectML`) | PASS (`compatible=True`, `source=Module02/06.phisilica.md`) |
| Changed architecture (`CPU` instead of `NPU`) | PASS (`compatible=False`, `mismatched=['architecture']`) |
| Missing capability (`backend=None`) | PASS (`compatible=False`, `missing=['backend']`, not guessed) |
| Custom callable probe (`os='macOS'`, `backend` omitted) | PASS (`compatible=False`, `mismatched=['os']`, `missing=['backend']`) |

## Deliberately Incorrect Assertion Check

Ran a fresh-process assertion expecting `compatible is True` for architecture `'CPU'`:

```text
AssertionError
Command exited with code 1
```

## Environment

- Operating System: macOS
- Python: Python 3.14.6
- Dependencies: Python standard library only
