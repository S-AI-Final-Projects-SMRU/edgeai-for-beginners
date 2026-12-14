# Expected vs Actual Results (R04-T007)

## Test Case 1: Worked Example Regression (`1024 <= 2048`)
- **Input:** `{'format': 'GGUF', 'path': 'Module04/applied-labs/r04-t007/fixtures/dummy_model.gguf', 'max_context': 2048}`, `requested_context=1024`
- **Expected:** `{'accepted': True, 'format': 'GGUF', 'path': 'dummy_model.gguf', 'max_context': 2048, 'requested_context': 1024, 'backend_invoked': False}`
- **Actual:** `{'accepted': True, 'format': 'GGUF', 'path': 'dummy_model.gguf', 'max_context': 2048, 'requested_context': 1024, 'backend_invoked': False}`
- **Status:** PASS

## Test Case 2: Boundary (`2048 <= 2048`)
- **Input:** `max_context=2048`, `requested_context=2048`
- **Expected:** `accepted=True`, `requested_context=2048`
- **Actual:** `accepted=True`, `requested_context=2048`
- **Status:** PASS

## Test Case 3: Over-Limit Context (`4096 > 2048`)
- **Input:** `max_context=2048`, `requested_context=4096`
- **Expected:** `ValueError: Requested context 4096 exceeds manifest max_context 2048`
- **Actual:** `ValueError: Requested context 4096 exceeds manifest max_context 2048`
- **Status:** PASS

## Test Case 4: Missing Local Model Path
- **Input:** `path='does_not_exist.gguf'`, `max_context=2048`, `requested_context=1024`
- **Expected:** `FileNotFoundError` without launching backend
- **Actual:** `FileNotFoundError` raised with `without launching backend`
- **Status:** PASS

## Test Case 5: Unsupported Format & Non-Positive Context
- **Input:** `format='ONNX'` and `requested_context=0`
- **Expected:** `ValueError` for each
- **Actual:** `ValueError` raised for each
- **Status:** PASS
