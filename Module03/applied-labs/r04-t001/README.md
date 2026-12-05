# R04-T001: Token Budget Preflight

## Overview

This project demonstrates a simple token-budget preflight check using Python.

It splits input text into whitespace-separated tokens, retains tokens within a configured budget, and reports how many tokens were removed.

**Note:** Whitespace splitting is a teaching approximation. It is not a real model tokenizer.

## Requirements

- Python 3
- No external dependencies

## Run the Example

From the repository root:

```bash
python3 Module03/applied-labs/r04-t001/example.py
```

## Expected Output

```text
{'retained_tokens': ['one', 'two', 'three'], 'removed_tokens': 1, 'truncated': True}
```

## Run Tests

```bash
python3 -m unittest discover -s Module03/applied-labs/r04-t001 -p "test_*.py"
```

## Test Coverage

- Normal input and truncation
- Empty input
- Negative budget rejection
- Zero budget

## Limitations

This example does not use a real model tokenizer, download a model, perform inference, or measure actual model memory usage.