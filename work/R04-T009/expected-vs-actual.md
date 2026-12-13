# Expected vs Actual Results (R04-T009)

## Test Case 1: Complete Fixture & Secret Redaction
- **Input:** `['python3', 'git']`, `{'python3', 'git'}`, `{'env': 'local', 'api_key': 'sk-demo-secret-999'}`, `['env', 'api_key']`
- **Expected:** `passed=True`, `failures=[]`, `redacted_config['api_key'] == '[REDACTED]'`
- **Actual:** `passed=True`, `failures=[]`, `redacted_config['api_key'] == '[REDACTED]'`
- **Status:** PASS

## Test Case 2: Missing Executable
- **Input:** `['python3', 'cmake']` with available `{'python3'}`
- **Expected:** `passed=False`, `missing_executables=['cmake']`, `missing_config_fields=[]`
- **Actual:** `passed=False`, `missing_executables=['cmake']`, `missing_config_fields=[]`
- **Status:** PASS

## Test Case 3: Absent Config Field
- **Input:** `{'api_key': 'sk-demo-secret-999'}` with required `['env', 'api_key']`
- **Expected:** `passed=False`, `missing_executables=[]`, `missing_config_fields=['env']`
- **Actual:** `passed=False`, `missing_executables=[]`, `missing_config_fields=['env']`
- **Status:** PASS

## Test Case 4: Three Controlled Configurations Evaluation
- **Input:** `minimal` (3 checks), `standard` (5 checks), `extended` (7 checks)
- **Expected:** `checks_total=[3, 5, 7]`, `redacted_count=[0, 1, 1]`, `passed=True`, `correct=True`
- **Actual:** `checks_total=[3, 5, 7]`, `redacted_count=[0, 1, 1]`, `passed=True`, `correct=True`
- **Status:** PASS
