# R04-T007 Verification Evidence

## Automated Unit Tests

Command:

```bash
python3 -m unittest discover -s Module04/applied-labs/r04-t007 -p "test_*.py" -v
```

Result:

- 6 tests executed
- 6 tests passed
- 0 failures
- Exit code: 0

## Fresh-Process Scenarios

| Scenario | Result |
|---|---|
| Worked example regression (`GGUF`, `max_context=2048`, `requested_context=1024`) | PASS (`accepted=True`, `backend_invoked=False`) |
| Exact boundary (`2048 <= 2048`) | PASS (`accepted=True`) |
| Over-limit context (`4096 > 2048`) | PASS (`ValueError` raised) |
| Missing local model path | PASS (`FileNotFoundError` raised without launching backend) |
| Non-GGUF format (`ONNX`) | PASS (`ValueError` raised) |
| Non-positive requested context (`0`) | PASS (`ValueError` raised) |

## Deliberately Incorrect Assertion Check

Command (run from repository root):

```bash
python3 -c "import sys; sys.path.insert(0, 'Module04/applied-labs/r04-t007'); from example import run_worked_example; assert run_worked_example()['requested_context'] == 4096"
```

Real output (exit code `1`):

```text
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys; sys.path.insert(0, 'Module04/applied-labs/r04-t007'); from example import run_worked_example; assert run_worked_example()['requested_context'] == 4096
                                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
```

## Environment

- Operating System: macOS
- Python: Python 3.14.6
- Dependencies: Python standard library only
