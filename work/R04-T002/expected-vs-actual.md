# Expected vs Actual Results (R04-T002)

## Test Case 1: Smallest Valid (Empty Input)
- **Input:** `""`, **Budget:** `3`
- **Expected:** `{'retained_tokens': [], 'removed_tokens': 0, 'truncated': False}`
- **Actual:** `{'retained_tokens': [], 'removed_tokens': 0, 'truncated': False}`
- **Status:** PASS

## Test Case 2: Smallest Valid (Single Token at Budget 1)
- **Input:** `"one"`, **Budget:** `1`
- **Expected:** `{'retained_tokens': ['one'], 'removed_tokens': 0, 'truncated': False}`
- **Actual:** `{'retained_tokens': ['one'], 'removed_tokens': 0, 'truncated': False}`
- **Status:** PASS

## Test Case 3: Exact Boundary (Fits Without Truncation)
- **Input:** `"one two three"`, **Budget:** `3`
- **Expected:** `{'retained_tokens': ['one', 'two', 'three'], 'removed_tokens': 0, 'truncated': False}`
- **Actual:** `{'retained_tokens': ['one', 'two', 'three'], 'removed_tokens': 0, 'truncated': False}`
- **Status:** PASS

## Test Case 4: One Over Boundary (Truncates 1 Token)
- **Input:** `"one two three four"`, **Budget:** `3`
- **Expected:** `{'retained_tokens': ['one', 'two', 'three'], 'removed_tokens': 1, 'truncated': True}`
- **Actual:** `{'retained_tokens': ['one', 'two', 'three'], 'removed_tokens': 1, 'truncated': True}`
- **Status:** PASS

## Test Case 5: Zero Budget Boundary (With Tokens)
- **Input:** `"one two"`, **Budget:** `0`
- **Expected:** `{'retained_tokens': [], 'removed_tokens': 2, 'truncated': True}`
- **Actual:** `{'retained_tokens': [], 'removed_tokens': 2, 'truncated': True}`
- **Status:** PASS

## Test Case 6: Zero Budget Boundary (Empty Input)
- **Input:** `""`, **Budget:** `0`
- **Expected:** `{'retained_tokens': [], 'removed_tokens': 0, 'truncated': False}`
- **Actual:** `{'retained_tokens': [], 'removed_tokens': 0, 'truncated': False}`
- **Status:** PASS

## Test Case 7: Smallest Invalid (Negative Budget)
- **Input:** `"one two"`, **Budget:** `-1`
- **Expected:** `ValueError("Budget cannot be negative")`
- **Actual:** `ValueError: Budget cannot be negative`
- **Status:** PASS
