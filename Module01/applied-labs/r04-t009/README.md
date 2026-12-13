# R04-T009: Installation Preflight Report — Evaluation Experiment

## Overview

This applied lab implements a **read-only** installation preflight check (`run_preflight`) and compares three small controlled configurations (`minimal`, `standard`, `extended`) on check coverage (`checks_total`), secret redaction count (`redacted_count`), and correctness.

**Simulation / Mock Notice:** Executable availability (`available_executables`) and configuration values (`config`) are simulated local fixtures. No tools are installed, no services are contacted, and no claims are made about real-world model accuracy.

## Requirements

- Python 3 (standard library only; no model download, GPU, paid provider, or physical device)

## Run the Example

From the repository root:

```bash
python3 Module01/applied-labs/r04-t009/example.py
```

## Run Tests

```bash
python3 -m unittest discover -s Module01/applied-labs/r04-t009 -p "test_*.py" -v
```
