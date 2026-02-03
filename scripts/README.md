# Utility Scripts

This directory contains helper scripts for development, deployment, and maintenance.

## Available Scripts

### `setup_pi.sh`
Initial Raspberry Pi setup:
- Install dependencies (TFLite, CAN utils)
- Configure network
- Set up systemd service
- Enable real-time kernel patches

**Usage:**
```bash
ssh pi@192.168.1.100
bash setup_pi.sh
```

### `deploy.py`
Automated deployment to Raspberry Pi:
- Cross-compile embedded code
- Copy binaries and models
- Restart services
- Run smoke tests

**Usage:**
```bash
python scripts/deploy.py --target 192.168.1.100 --model models/tflite/cognitive_load.tflite
```

### `data_collection.py`
Manual data collection utility:
- Start sensor streaming
- Record to CSV
- Annotate cognitive load states
- Export for training

**Usage:**
```bash
python scripts/data_collection.py --duration 300 --output data/raw/session_001.csv
```

### `benchmark.py`
Performance benchmarking:
- Measure inference latency
- Test end-to-end loop timing
- Generate performance reports

**Usage:**
```bash
python scripts/benchmark.py --model models/tflite/cognitive_load.tflite --iterations 1000
```

## Creating New Scripts

When adding scripts:
1. Add shebang: `#!/usr/bin/env python3` or `#!/bin/bash`
2. Include docstring/comments explaining purpose
3. Accept command-line arguments with `argparse` (Python) or `getopts` (Bash)
4. Update this README
5. Make executable: `chmod +x script_name.py`
