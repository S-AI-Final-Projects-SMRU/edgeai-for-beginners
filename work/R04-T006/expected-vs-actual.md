# Expected vs Actual Results (R04-T006)

## Test Case 1: Normal Input & Truncation
- **Input:** `"one two three four"`, **Budget:** `3`
- **Expected:** `{'retained_tokens': ['one', 'two', 'three'], 'removed_tokens': 1, 'truncated': True}`
- **Actual:** `{'retained_tokens': ['one', 'two', 'three'], 'removed_tokens': 1, 'truncated': True}`
- **Status:** PASS

## Test Case 2: Empty Input
- **Input:** `""`, **Budget:** `3`
- **Expected:** `{'retained_tokens': [], 'removed_tokens': 0, 'truncated': False}`
- **Actual:** `{'retained_tokens': [], 'removed_tokens': 0, 'truncated': False}`
- **Status:** PASS

## Test Case 3: Zero Budget
- **Input:** `"one two"`, **Budget:** `0`
- **Expected:** `{'retained_tokens': [], 'removed_tokens': 2, 'truncated': True}`
- **Actual:** `{'retained_tokens': [], 'removed_tokens': 2, 'truncated': True}`
- **Status:** PASS

## Test Case 4: Negative Budget
- **Input:** `"one two"`, **Budget:** `-1`
- **Expected:** `ValueError("Budget cannot be negative")`
- **Actual:** `ValueError: Budget cannot be negative`
- **Status:** PASS

## Test Case 5: Before/After Refactoring Equivalence
- **Input:** All fixtures (`("one two three four", 3)`, `("one two three", 3)`, `("", 3)`, `("one two", 0)`, `("", 0)`, `("one two", -1)`)
- **Expected:** `preflight(text, budget) == preflight_baseline(text, budget)`
- **Actual:** Identical outputs and `ValueError` behavior across all fixtures
- **Status:** PASS
