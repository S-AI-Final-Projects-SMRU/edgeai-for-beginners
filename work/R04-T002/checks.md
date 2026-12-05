# R04-T002 Verification Evidence

## Automated Unit Tests

Command:

```bash
python3 -m unittest discover -s Module01/applied-labs/r04-t002 -p "test_*.py" -v
```

Result:

- 7 tests executed
- 7 tests passed
- 0 failures
- Exit code: 0

## Fresh-Process Scenarios

| Scenario | Category | Result |
|---|---|---|
| `("", 3)` | Smallest valid (empty) | PASS |
| `("one", 1)` | Smallest valid (1 token) | PASS |
| `("one two three", 3)` | Exact boundary (fits) | PASS |
| `("one two three four", 3)` | One over boundary (truncates) | PASS |
| `("one two", 0)` | Zero budget boundary | PASS |
| `("", 0)` | Zero budget + empty | PASS |
| `("one two", -1)` | Smallest invalid (`budget=-1`) | PASS — `ValueError` raised |

## Deliberately Incorrect Assertion Check

Ran a fresh-process assertion expecting `["one", "two"]` instead of `["one", "two", "three"]` for `preflight("one two three four", 3)`:

```text
AssertionError
Command exited with code 1
```

## Environment

- Operating System: macOS
- Python: Python 3.14.6
- Dependencies: Python standard library only
