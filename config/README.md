# Configuration Files

This directory contains all configuration files for the project.

## Files

### `training_config.yaml`
Machine learning training hyperparameters:
- Model architecture
- Learning rate, batch size
- Data augmentation settings
- Cross-validation splits

### `deployment_config.yaml`
Raspberry Pi deployment configuration:
- Network settings (IP, ports)
- GPIO pin mappings
- Inference batch sizes
- Real-time constraints

### `hardware_mapping.json`
Hardware interface definitions:
- CAN bus IDs
- Sensor data formats
- UDP packet structures
- HMI display layouts

## Usage

Load configurations in Python:
```python
import yaml

with open('config/training_config.yaml', 'r') as f:
    config = yaml.safe_load(f)
```

Reference in MATLAB:
```matlab
config = jsondecode(fileread('config/hardware_mapping.json'));
```

## Best Practices

- **Version control**: Commit default configs
- **Local overrides**: Use `*.local.yaml` (git-ignored) for personal settings
- **Secrets**: Never commit credentials; use environment variables
- **Documentation**: Comment all non-obvious parameters
