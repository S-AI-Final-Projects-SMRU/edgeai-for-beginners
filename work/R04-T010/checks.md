# R04-T010 Verification Evidence

## Automated Unit Tests

Command:

```bash
python3 -m unittest discover -s Module01/applied-labs/r04-t010 -p "test_*.py" -v
```

Result:

- 7 tests executed
- 7 tests passed
- 0 failures
- Exit code: 0

## Fresh-Process Scenarios

| Scenario | Result |
|---|---|
| Normal input `("one two three four", 3)` | PASS (`['one', 'two', 'three']`, `removed=1`, `truncated=True`) |
| Empty input `("", 3)` | PASS (`[]`, `removed=0`, `truncated=False`) |
| Zero budget `("one two", 0)` | PASS (`[]`, `removed=2`, `truncated=True`) |
| Negative budget `("one two", -1)` | PASS (`ValueError` raised) |
| Q1 Predict output `("alpha beta gamma", 2)` | PASS |
| Q2 Diagnose failure `("one two", -2)` | PASS (`ValueError` raised) |
| Q3 Boundary policy `("one two three", 3)` | PASS (`truncated=False`) |

## Deliberately Incorrect Assertion Check

Command (run from repository root):

```bash
python3 -c "import sys; sys.path.insert(0, 'Module01/applied-labs/r04-t010'); from example import preflight; assert preflight('one two three four', 3)['retained_tokens'] == ['one', 'two']"
```

Real output (exit code `1`):

```text
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys; sys.path.insert(0, 'Module01/applied-labs/r04-t010'); from example import preflight; assert preflight('one two three four', 3)['retained_tokens'] == ['one', 'two']
                                                                                                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
```

## Environment

- Operating System: macOS
- Python: Python 3.14.6
- Dependencies: Python standard library only
