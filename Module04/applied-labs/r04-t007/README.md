# R04-T007: Local Model-File Preflight — Worked Example with Checks

## Overview

This applied lab validates a local GGUF model manifest (`format`, `path`, `max_context`, and `requested_context`) before invoking a backend. It publishes a worked input-to-output example and executes that exact example as a regression test.

**Simulation / Dummy Fixture Notice:** `fixtures/dummy_model.gguf` is a 39-byte placeholder text file, not real model weights or a binary GGUF header. No `llama.cpp` binary is launched and no model inference occurs.

## Requirements

- Python 3 (standard library only; no model download, GPU, paid provider, or physical device)

## Run the Example

From the repository root:

```bash
python3 Module04/applied-labs/r04-t007/example.py
```

## Run Tests

```bash
python3 -m unittest discover -s Module04/applied-labs/r04-t007 -p "test_*.py" -v
```

## Limitations

Where the simplification stops: real GGUF files contain binary magic headers, tensor metadata, and quantized weights, and real `llama.cpp` validates binary structure and available RAM/VRAM.
