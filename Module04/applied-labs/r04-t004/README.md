# R04-T004: Optimization-Stage Ordering — Invariant and State Trace

## Overview

This applied lab validates a simulated EdgeAI optimization pipeline before execution:
1. `export` precedes `quantize`
2. `quantize` precedes `benchmark`
3. Every stage consumes a known `input_artifact` and produces a new `output_artifact`
4. An intermediate state snapshot is recorded after each step and linked to the final output via explicit invariants.

**Simulation / Mock Notice:** Stage execution and artifact IDs (`base-model`, `onnx-model`, `int4-model`, `bench-report`) are simulated local metadata fixtures. No real model export, quantization, or hardware benchmarking is performed.

## Requirements

- Python 3 (standard library only; no model download, GPU, paid provider, or physical device)

## Run the Example

From the repository root:

```bash
python3 Module04/applied-labs/r04-t004/example.py
```

## Run Tests

```bash
python3 -m unittest discover -s Module04/applied-labs/r04-t004 -p "test_*.py" -v
```

## Limitations

This lab validates plan ordering and artifact provenance metadata only; it does not run ONNX/Olive/Llama.cpp conversions or measure real latency, memory, or accuracy.
