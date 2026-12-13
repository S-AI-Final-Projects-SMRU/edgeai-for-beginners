# Expected vs Actual Results (R04-T008)

## Test Case 1: Valid `[export, quantize, benchmark]`
- **Input:** `export -> quantize -> benchmark` with valid artifact IDs
- **Expected:** `accepted=True`, `stages=['export', 'quantize', 'benchmark']`
- **Actual:** `accepted=True`, `stages=['export', 'quantize', 'benchmark']`
- **Status:** PASS

## Test Case 2: `benchmark` Before `quantize`
- **Input:** `export -> benchmark -> quantize`
- **Expected:** `ValueError` mentioning `'benchmark' requires 'quantize' first`
- **Actual:** `ValueError` raised with expected message
- **Status:** PASS

## Test Case 3: Unknown Artifact Reference
- **Input:** `quantize` referencing `'unknown-artifact'`
- **Expected:** `ValueError` mentioning `Unknown or missing input artifact 'unknown-artifact'`
- **Actual:** `ValueError` raised with expected message
- **Status:** PASS

## Test Case 4: Failure & Recovery Sequence
- **Input:** `[invalid_plan(missing-onnx), valid_plan(export->quantize->benchmark)]`
- **Expected:** `outcomes[0]['accepted'] is False` (explaining `missing-onnx`) and `outcomes[1]['accepted'] is True` (`['export', 'quantize', 'benchmark']`)
- **Actual:** `outcomes[0]['accepted'] is False` and `outcomes[1]['accepted'] is True`
- **Status:** PASS
