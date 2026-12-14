# R04-T006: Token-Budget Preflight — Refactored Teaching Example

## Overview

This applied lab implements a deterministic local token-budget preflight check, then refactors it by extracting a single named responsibility (`truncate_to_budget`) while preserving the exact public contract and proving before/after equivalence against `preflight_baseline`.

**Teaching Approximation Notice:** Whitespace splitting (`str.split()`) is a teaching approximation, not a real model tokenizer.

## Requirements

- Python 3 (standard library only; no model download, GPU, paid provider, or physical device)

## Run the Example

From the repository root:

```bash
python3 Module05/applied-labs/r04-t006/example.py
```

## Expected Output

```text
{'retained_tokens': ['one', 'two', 'three'], 'removed_tokens': 1, 'truncated': True}
```

## Run Tests

```bash
python3 -m unittest discover -s Module05/applied-labs/r04-t006 -p "test_*.py" -v
```

## Limitations

This example does not use a real model tokenizer, download a model, perform inference, or measure actual device memory or latency.
