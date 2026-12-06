# Expected vs Actual Results

## Test Case 1: Normal Input

**Input:** `one two three four`  
**Budget:** `3`

**Expected:**
- Retained tokens: `["one", "two", "three"]`
- Removed tokens: `1`
- Truncated: `True`

**Actual:**
- Retained tokens: `["one", "two", "three"]`
- Removed tokens: `1`
- Truncated: `True`

**Status:** PASS

## Test Case 2: Empty Input

**Input:** `""`  
**Budget:** `3`

**Expected:**
- Retained tokens: `[]`
- Removed tokens: `0`
- Truncated: `False`

**Actual:**
- Retained tokens: `[]`
- Removed tokens: `0`
- Truncated: `False`

**Status:** PASS

## Test Case 3: Zero Budget

**Input:** `one two`  
**Budget:** `0`

**Expected:**
- Retained tokens: `[]`
- Removed tokens: `2`
- Truncated: `True`

**Actual:**
- Retained tokens: `[]`
- Removed tokens: `2`
- Truncated: `True`

**Status:** PASS

## Test Case 4: Negative Budget

**Input:** `one two`  
**Budget:** `-1`

**Expected:** `ValueError`

**Actual:** `ValueError` is raised by the implementation.

**Status:** PASS