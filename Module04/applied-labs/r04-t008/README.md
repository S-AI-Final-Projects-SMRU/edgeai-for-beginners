# R04-T008: Optimization-Stage Ordering — Failure and Recovery Example

## Overview

This applied lab validates a simulated optimization plan (`export -> quantize -> benchmark`) with input/output artifact IDs, exercises a documented invalid/missing-data case (`missing-onnx`), explains the error, and demonstrates clean recovery on the next valid plan via `run_with_recovery(...)`.

**Simulation / Mock Notice:** Stage names and artifact IDs (`base-model`, `onnx-model`, `int4-model`, `bench-report`) are simulated local metadata fixtures. No real Microsoft Olive passes, ONNX Runtime sessions, or hardware benchmarks are executed.

## Requirements

- Python 3 (standard library only; no model download, GPU, paid provider, or physical device)

## Run the Example

From the repository root:

```bash
python3 Module04/applied-labs/r04-t008/example.py
```

## Run Tests

```bash
python3 -m unittest discover -s Module04/applied-labs/r04-t008 -p "test_*.py" -v
```
