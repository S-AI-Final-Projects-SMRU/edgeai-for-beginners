# R04-T006 Verification Evidence

## Automated Unit Tests

Command:

```bash
python3 -m unittest discover -s Module05/applied-labs/r04-t006 -p "test_*.py" -v
```

Result:

- 6 tests executed
- 6 tests passed
- 0 failures
- Exit code: 0

## Fresh-Process Scenarios

| Scenario | Result |
|---|---|
| Normal input `("one two three four", 3)` | PASS (`retained_tokens=['one', 'two', 'three']`, `removed_tokens=1`, `truncated=True`) |
| Empty input `("", 3)` | PASS (`retained_tokens=[]`, `removed_tokens=0`, `truncated=False`) |
| Zero budget `("one two", 0)` | PASS (`retained_tokens=[]`, `removed_tokens=2`, `truncated=True`) |
| Negative budget `("one two", -1)` | PASS (`ValueError` raised) |
| Extracted `truncate_to_budget` helper | PASS |
| Before/after equivalence (`preflight` vs `preflight_baseline`) | PASS across all 5 fixtures + negative budget |

## Deliberately Incorrect Assertion Check

Ran a fresh-process assertion expecting `['one', 'two']` instead of `['one', 'two', 'three']`:

```text
AssertionError
Command exited with code 1
```

## Environment

- Operating System: macOS
- Python: Python 3.14.6
- Dependencies: Python standard library only
