# R04-T005: Platform-Compatibility Preflight — Offline Service Adapter

## Overview

This applied lab implements a manifest-driven platform-compatibility preflight check using requirements extracted from `Module02/06.phisilica.md` (`OS: Windows 11`, `Architecture: NPU`, `Backend: Windows ML / DirectML`). All hardware/platform inspection is placed behind a callable interface (`PlatformProbe`) with a deterministic local adapter (`make_local_probe`).

## Simulation / Mock Notice & Real-Service Boundaries

The local probe adapter simulates platform capability responses deterministically so the checker runs on any OS without Windows 11 Copilot+ hardware.

**What this mock does NOT establish:**
- Whether a real Windows 11 device has an active NPU driver or Copilot+ certification.
- Whether the Windows App SDK (`Microsoft.AI.PhiSilica`) or DirectML runtime is installed.
- Whether `PhiSilicaModel.CreateAsync(...)` succeeds or achieves any specific throughput/power metric.

## Requirements

- Python 3 (standard library only; no model download, GPU, paid provider, or physical device)

## Run the Example

From the repository root:

```bash
python3 Module02/applied-labs/r04-t005/example.py
```

## Run Tests

```bash
python3 -m unittest discover -s Module02/applied-labs/r04-t005 -p "test_*.py" -v
```
