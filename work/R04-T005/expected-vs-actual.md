# Expected vs Actual Results (R04-T005)

## Test Case 1: Matching Lesson Requirements
- **Input:** `make_local_probe('Windows 11', 'NPU', 'Windows ML / DirectML')`
- **Expected:** `compatible=True`, `missing_capabilities=[]`, `mismatched_fields={}`, `lesson_source='Module02/06.phisilica.md'`
- **Actual:** `compatible=True`, `missing_capabilities=[]`, `mismatched_fields={}`, `lesson_source='Module02/06.phisilica.md'`
- **Status:** PASS

## Test Case 2: Changed Architecture
- **Input:** `make_local_probe('Windows 11', 'CPU', 'Windows ML / DirectML')`
- **Expected:** `compatible=False`, `mismatched_fields={'architecture': {'expected': 'NPU', 'actual': 'CPU'}}`
- **Actual:** `compatible=False`, `mismatched_fields={'architecture': {'expected': 'NPU', 'actual': 'CPU'}}`
- **Status:** PASS

## Test Case 3: Missing Capability (Reported, Not Guessed)
- **Input:** `make_local_probe('Windows 11', 'NPU', None)`
- **Expected:** `compatible=False`, `missing_capabilities=['backend']`, `mismatched_fields={}`
- **Actual:** `compatible=False`, `missing_capabilities=['backend']`, `mismatched_fields={}`
- **Status:** PASS

## Test Case 4: Custom Callable Probe Independence
- **Input:** `lambda: {'os': 'macOS', 'architecture': 'NPU'}`
- **Expected:** `compatible=False`, `missing_capabilities=['backend']`, `'os' in mismatched_fields`
- **Actual:** `compatible=False`, `missing_capabilities=['backend']`, `'os' in mismatched_fields`
- **Status:** PASS
