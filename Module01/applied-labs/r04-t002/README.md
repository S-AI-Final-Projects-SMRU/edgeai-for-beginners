# R04-T002: Token Budget Preflight — Boundary-Case Lesson Extension

## Overview

This applied lab demonstrates a deterministic local token-budget preflight check using Python's standard library. It emphasizes the **smallest valid**, **exact boundary**, and **smallest invalid** cases and documents the exact truncation boundary decision.

**Teaching Approximation Notice:** Whitespace splitting (`str.split()`) is a teaching approximation, not a real model tokenizer (such as BPE, WordPiece, or SentencePiece).

## Boundary Decision

For `tokens = text.split()`:
- **Invalid (`budget < 0`):** Raises `ValueError("Budget cannot be negative")`.
- **Within/At Boundary (`len(tokens) <= budget`):** Retains all tokens, `removed_tokens = 0`, `truncated = False`.
- **Over Boundary (`len(tokens) > budget`):** Retains `tokens[:budget]`, `removed_tokens = len(tokens) - budget`, `truncated = True`.

## Requirements

- Python 3 (standard library only; no model download, GPU, paid provider, or physical device)

## Run the Example

From the repository root:

```bash
python3 Module01/applied-labs/r04-t002/example.py
```

## Expected Output

```text
Smallest valid (empty): {'retained_tokens': [], 'removed_tokens': 0, 'truncated': False}
Exact boundary (fits): {'retained_tokens': ['one', 'two', 'three'], 'removed_tokens': 0, 'truncated': False}
One over boundary (truncates): {'retained_tokens': ['one', 'two', 'three'], 'removed_tokens': 1, 'truncated': True}
Zero budget boundary: {'retained_tokens': [], 'removed_tokens': 2, 'truncated': True}
Smallest invalid (budget=-1): ValueError: Budget cannot be negative
```

## Run Tests

```bash
python3 -m unittest discover -s Module01/applied-labs/r04-t002 -p "test_*.py" -v
```

## Limitations

This example does not use a real model tokenizer, download a model, perform inference, or measure actual device memory or latency.
