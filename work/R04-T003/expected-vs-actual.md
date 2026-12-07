# Expected vs Actual Results (R04-T003)

## Test Case 1: Complete Fixture (Secret Redacted)
- **Inputs:** `required_executables=['foundry', 'python3']`, `available_executables={'foundry', 'python3'}`, `config={'model': 'phi-4-mini', 'base_url': 'http://localhost:8000', 'api_key': 'sk-demo-secret-98765'}`, `required_fields=['model', 'base_url', 'api_key']`
- **Expected:** `passed=True`, `failures=[]`, `redacted_config['api_key'] == '[REDACTED]'` (secret never printed)
- **Actual:** `passed=True`, `failures=[]`, `redacted_config['api_key'] == '[REDACTED]'`
- **Status:** PASS

## Test Case 2: Missing Executable
- **Inputs:** `available_executables={'python3'}` (missing `'foundry'`), complete config
- **Expected:** `passed=False`, `missing_executables=['foundry']`, `missing_config_fields=[]`, 1 actionable executable failure
- **Actual:** `passed=False`, `missing_executables=['foundry']`, `missing_config_fields=[]`, 1 actionable executable failure
- **Status:** PASS

## Test Case 3: Absent Config Field
- **Inputs:** `available_executables={'foundry', 'python3'}`, `config={'model': 'phi-4-mini', 'api_key': 'sk-demo-secret-98765'}` (missing `'base_url'`)
- **Expected:** `passed=False`, `missing_executables=[]`, `missing_config_fields=['base_url']`, 1 actionable config failure
- **Actual:** `passed=False`, `missing_executables=[]`, `missing_config_fields=['base_url']`, 1 actionable config failure
- **Status:** PASS

## Test Case 4: Both Missing (Separate Failures)
- **Inputs:** `available_executables={'python3'}`, `config={'model': 'phi-4-mini'}`
- **Expected:** `passed=False`, `missing_executables=['foundry']`, `missing_config_fields=['base_url', 'api_key']`, 3 separate failures
- **Actual:** `passed=False`, `missing_executables=['foundry']`, `missing_config_fields=['base_url', 'api_key']`, 3 separate failures
- **Status:** PASS

## Test Case 5: Two-Approach Comparison (`run_preflight` vs `simple_expected_pass` & Expected Table)
- **Inputs:** Identical fixtures for complete, missing executable, and absent config field
- **Expected:** `direct['passed'] == simple == expected_pass` on all cases
- **Actual:** `direct['passed'] == simple == expected_pass` on all 3 cases
- **Status:** PASS
