# R04-T001 Verification Evidence

## Automated Unit Tests

Command:

```bash
python3 -m unittest discover -s Module03/applied-labs/r04-t001 -p "test_*.py" -v
```

Result:

- 4 tests executed
- 4 tests passed
- 0 failures

## Fresh-Process Scenarios

| Scenario | Result |
|---|---|
| Normal input | PASS |
| Empty input | PASS |
| Negative budget | PASS — ValueError raised |
| Zero budget | PASS |

## Deliberately Incorrect Expected Result

Temporarily changed the expected retained tokens from `["one", "two", "three"]` to `["one", "two"]`.

The test suite correctly reported:

```text
AssertionError
Ran 4 tests
FAILED (failures=1)
```

The original test file was restored from its backup.

## Final Verification

The full test suite was run again after restoration:

```text
Ran 4 tests
OK
```

## Environment

- Operating System: macOS
- Python: 3.14.6
- Dependencies: Python standard library only
