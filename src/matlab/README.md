# MATLAB/Simulink Models

This directory contains vehicle dynamics models, control algorithms, and PIL validation setups.

## Structure

```
matlab/
├── models/                # Simulink models (.slx)
├── scripts/               # MATLAB scripts (.m)
├── functions/             # Reusable functions
├── data_dictionaries/     # Simulink data dictionaries
├── code_generation/       # Generated C code configuration
└── tests/                 # MIL/SIL test harnesses
```

## Key Models

### Vehicle Dynamics Plant
- **File**: `models/vehicle_plant.slx`
- **Description**: Simulates vehicle physics (lateral/longitudinal dynamics)
- **Inputs**: Steering angle, throttle, brake
- **Outputs**: Vehicle state (position, velocity, acceleration)

### Control Algorithm
- **File**: `models/cognitive_load_controller.slx`
- **Description**: Mitigation logic (Lane Keep Assist, HMI adaptation)
- **Inputs**: Cognitive load estimate, vehicle state
- **Outputs**: Control commands

### PIL Setup
- **File**: `models/pil_validation.slx`
- **Description**: Processor-in-the-Loop test with Raspberry Pi
- **Communication**: UDP/TCP between Simulink and Pi

## Running Simulations

1. Open MATLAB (R2023b or later recommended)
2. Add project to path: `addpath(genpath(pwd))`
3. Open model: `open_system('models/vehicle_plant.slx')`
4. Run: Press Ctrl+T or click "Run"

## Code Generation

Generate C code from Simulink models:

```matlab
% Configure for embedded target
set_param('cognitive_load_controller', 'SystemTargetFile', 'ert.tlc');
slbuild('cognitive_load_controller');
```

Generated code will be in `code_generation/cognitive_load_controller_ert_rtw/`

## Polyspace Analysis

Run static analysis on generated code:

```matlab
% In MATLAB Command Window
polyspace_results = polyspaceroot;
% Configure Polyspace project via GUI or scripting
```

## V-Model Validation

1. **MIL (Model-in-the-Loop)**: Validate control logic in Simulink
2. **SIL (Software-in-the-Loop)**: Test generated C code on host PC
3. **PIL (Processor-in-the-Loop)**: Test compiled code on Raspberry Pi

## Dependencies

- MATLAB R2023b+
- Simulink
- Automated Driving Toolbox
- Embedded Coder
- Polyspace Bug Finder / Code Prover
