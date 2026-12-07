# Expected vs Actual Results (R04-T004)

## Test Case 1: Valid `[export, quantize, benchmark]` & State-Trace Invariants
- **Input:** `initial_artifacts=('base-model',)`, 3-stage plan `export -> quantize -> benchmark`
- **Expected:** `accepted=True`, `stages=['export', 'quantize', 'benchmark']`, `final_output_artifact='bench-report'`, 3-step `trace` matching monotonic `known_artifacts` and final output
- **Actual:** `accepted=True`, `stages=['export', 'quantize', 'benchmark']`, `final_output_artifact='bench-report'`, all trace invariants satisfied
- **Status:** PASS

## Test Case 2: Reject `benchmark` Before `quantize`
- **Input:** `export -> benchmark -> quantize`
- **Expected:** `ValueError` mentioning `'benchmark' requires 'quantize' first`
- **Actual:** `ValueError` raised with expected message
- **Status:** PASS

## Test Case 3: Reject Unknown Artifact Reference
- **Input:** `quantize` referencing `missing-artifact`
- **Expected:** `ValueError` mentioning `Unknown input artifact 'missing-artifact'`
- **Actual:** `ValueError` raised with expected message
- **Status:** PASS

## Test Case 4: Reject Empty Plan
- **Input:** `[]`
- **Expected:** `ValueError`
- **Actual:** `ValueError` raised
- **Status:** PASS
