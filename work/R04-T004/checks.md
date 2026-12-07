# R04-T004 Verification Evidence

## Automated Unit Tests

Command:

```bash
python3 -m unittest discover -s Module04/applied-labs/r04-t004 -p "test_*.py" -v
```

Result:

- 4 tests executed
- 4 tests passed
- 0 failures
- Exit code: 0

## Fresh-Process Scenarios

| Scenario | Result |
|---|---|
| `[export, quantize, benchmark]` + state-trace invariants | PASS (`accepted=True`, `final_output_artifact='bench-report'`) |
| `benchmark` before `quantize` | PASS (`ValueError` raised) |
| Unknown input artifact reference | PASS (`ValueError` raised) |
| Empty plan | PASS (`ValueError` raised) |

## Deliberately Incorrect Assertion Check

Ran a fresh-process assertion expecting `final_output_artifact == 'wrong-artifact'` instead of `'onnx-model'`:

```text
AssertionError
Command exited with code 1
```

## Environment

- Operating System: macOS
- Python: Python 3.14.6
- Dependencies: Python standard library only
