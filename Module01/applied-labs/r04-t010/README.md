# R04-T010: Token-Budget Preflight — Scenario Assessment

## Overview

This applied lab implements a deterministic local token-budget preflight check and pairs it with three applied assessment questions (predict an output, diagnose a failure, and choose a boundary policy), each backed by a rationale and executable `unittest` check.

**Teaching Approximation Notice:** Whitespace splitting (`str.split()`) is a teaching approximation, not a real model tokenizer. Real tokenizers use subword vocabularies (e.g., BPE, WordPiece, SentencePiece).

## Requirements

- Python 3 (standard library only; no model download, GPU, paid provider, or physical device)

## Run the Example

From the repository root:

```bash
python3 Module01/applied-labs/r04-t010/example.py
```

## Run Tests

```bash
python3 -m unittest discover -s Module01/applied-labs/r04-t010 -p "test_*.py" -v
```
