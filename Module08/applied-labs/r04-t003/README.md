# R04-T003: Installation Preflight Report — Compare Two Approaches

## Overview

This applied lab implements a **read-only** installation preflight check for Foundry Local setup using deterministic local fixtures. It verifies explicitly listed executables and configuration fields without installing software, starting services, or contacting remote endpoints, and ensures secret values are never printed.

**Simulation / Mock Notice:** Executable availability (`available_executables`) and configuration dictionaries (`config`) are simulated local fixtures for deterministic testing, not live OS PATH scans or running Foundry Local service probes.

## Two-Approach Comparison (Identical Inputs)

1. **Approach A (`run_preflight`):** Direct implementation returning a structured report (`passed`, `missing_executables`, `missing_config_fields`, separate actionable `failures`, and `redacted_config`).
2. **Approach B (`simple_expected_pass` + expected-result table):** Independent boolean calculation (`set(required_executables).issubset(...) and all(...)`) cross-checked against an explicit expected-result table on identical inputs.

## Requirements

- Python 3 (standard library only; no model download, GPU, paid provider, or physical device)

## Run the Example

From the repository root:

```bash
python3 Module08/applied-labs/r04-t003/example.py
```

## Run Tests

```bash
python3 -m unittest discover -s Module08/applied-labs/r04-t003 -p "test_*.py" -v
```

## Limitations

This lab does not invoke `foundry` binaries, modify PATH/environment variables, download models, or connect to `http://localhost:8000` or Azure endpoints.
