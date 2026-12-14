# Expected vs Actual Results (R04-T010)

## Test Case 1: Normal Input & Truncation
- **Input:** `"one two three four"`, **Budget:** `3`
- **Expected:** `{'retained_tokens': ['one', 'two', 'three'], 'removed_tokens': 1, 'truncated': True}`
- **Actual:** `{'retained_tokens': ['one', 'two', 'three'], 'removed_tokens': 1, 'truncated': True}`
- **Status:** PASS

## Test Case 2: Empty Input & Zero/Negative Budget
- **Inputs:** `("", 3)`, `("one two", 0)`, `("one two", -1)`
- **Expected:** `([], 0, False)`, `([], 2, True)`, `ValueError`
- **Actual:** `([], 0, False)`, `([], 2, True)`, `ValueError`
- **Status:** PASS

## Test Case 3: Applied Question 1 (Predict Output)
- **Input:** `("alpha beta gamma", 2)`
- **Expected:** `{'retained_tokens': ['alpha', 'beta'], 'removed_tokens': 1, 'truncated': True}`
- **Actual:** `{'retained_tokens': ['alpha', 'beta'], 'removed_tokens': 1, 'truncated': True}`
- **Status:** PASS

## Test Case 4: Applied Question 2 (Diagnose Failure)
- **Input:** `("one two", -2)`
- **Expected:** `ValueError("Budget cannot be negative")`
- **Actual:** `ValueError: Budget cannot be negative`
- **Status:** PASS

## Test Case 5: Applied Question 3 (Boundary Policy)
- **Input:** `("one two three", 3)`
- **Expected:** `{'retained_tokens': ['one', 'two', 'three'], 'removed_tokens': 0, 'truncated': False}`
- **Actual:** `{'retained_tokens': ['one', 'two', 'three'], 'removed_tokens': 0, 'truncated': False}`
- **Status:** PASS
