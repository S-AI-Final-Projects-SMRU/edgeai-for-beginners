# R04-T008 Verification Evidence

## Automated Unit Tests

Command:

```bash
python3 -m unittest discover -s Module04/applied-labs/r04-t008 -p "test_*.py" -v
```

Result:

- 4 tests executed
- 4 tests passed
- 0 failures
- Exit code: 0

## Fresh-Process Scenarios

| Scenario | Result |
|---|---|
| `[export, quantize, benchmark]` | PASS (`accepted=True`) |
| `benchmark` before `quantize` | PASS (`ValueError` raised) |
| Unknown artifact reference | PASS (`ValueError` raised) |
| Failure (`missing-onnx`) and recovery on next valid plan | PASS (`accepted=False` then `accepted=True`) |

## Deliberately Incorrect Assertion Check

Command (run from repository root):

```bash
python3 -c "import sys; sys.path.insert(0, 'Module04/applied-labs/r04-t008'); from example import run_with_recovery; out = run_with_recovery([[{'stage': 'export', 'input_artifact': 'base-model', 'output_artifact': 'onnx-model'}, {'stage': 'quantize', 'input_artifact': 'missing-onnx', 'output_artifact': 'int4-model'}]]); assert out[0]['accepted'] is True"
```

Real output (exit code `1`):

```text
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys; sys.path.insert(0, 'Module04/applied-labs/r04-t008'); from example import run_with_recovery; out = run_with_recovery([[{'stage': 'export', 'input_artifact': 'base-model', 'output_artifact': 'onnx-model'}, {'stage': 'quantize', 'input_artifact': 'missing-onnx', 'output_artifact': 'int4-model'}]]); assert out[0]['accepted'] is True
                                                                                                                                                                                                                                                                                                                                 ^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
```

## Environment

- Operating System: macOS
- Python: Python 3.14.6
- Dependencies: Python standard library only
