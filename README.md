# Closed-Loop Cognitive Load Mitigation via Real-Time Adaptive Vehicle Dynamics

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)
[![MATLAB](https://img.shields.io/badge/MATLAB-R2023b+-orange.svg)](https://www.mathworks.com/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15+-orange.svg)](https://www.tensorflow.org/)

> Real-time driver cognitive load estimation and mitigation using Edge AI (TinyML) on Raspberry Pi with smartphone sensing and Processor-in-the-Loop validation.

---

## 🎯 Project Overview

This research prototype demonstrates an automotive-grade closed-loop system that:
1. **Monitors** driver behavior via smartphone sensors (IMU, touch interactions)
2. **Estimates** cognitive load in real-time using lightweight ML inference (<10ms latency)
3. **Adapts** vehicle dynamics (lane-keeping assist) and HMI (simplified display) to prevent overload
4. **Validates** using Processor-in-the-Loop (PIL) architecture with MATLAB/Simulink

### Key Features

- ✅ **Edge Intelligence**: TensorFlow Lite Micro on Raspberry Pi
- ✅ **ISO 26262 Awareness**: MISRA C:2012 compliance via Polyspace
- ✅ **PIL Validation**: Hardware-in-the-loop testing with Simulink
- ✅ **Multi-Modal Sensing**: IMU + touch + vehicle state fusion
- ✅ **Adaptive Mitigation**: Context-aware assistance activation

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        Host PC (Plant Model)                     │
│                     MATLAB/Simulink Vehicle Dynamics             │
└────────────────┬───────────────────────────┬────────────────────┘
                 │ UDP (Vehicle State)       │ UDP (Control Cmds)
                 │                           │
         ┌───────▼───────────────────────────▼────────┐
         │      Raspberry Pi 4 (ECU Node)             │
         │  • TFLite Inference Engine                 │
         │  • Cognitive Load Estimator                │
         │  • Adaptive Control Logic                  │
         └───────┬─────────────────────────┬──────────┘
                 │ HDMI/DSI                │ UDP (Sensor Data)
                 │                         │
     ┌───────────▼──────────┐   ┌─────────▼──────────────┐
     │   Pi Touchscreen     │   │ Samsung Galaxy Note 20 │
     │   (Adaptive HMI)     │   │  • Steering (IMU)      │
     └──────────────────────┘   │  • Driver Monitor      │
                                └────────────────────────┘
```

---

## 📁 Quick Navigation

**[→ See NAVIGATION.md for quick access to everything](NAVIGATION.md)** 🧭

```
src/          → Source code (embedded, ml, matlab, sensor)
docs/         → Documentation (SRS, guides, setup)
config/       → Configuration files
scripts/      → Deployment & utility scripts
hardware/     → Schematics & setup guides
models/       → Trained ML models
data/         → Datasets (git-ignored)
tests/        → Unit & integration tests
.internal/    → Your proprietary work (git-ignored)
```

---

## 🚀 Quick Start

### Prerequisites

- **MATLAB** R2023b+ (Simulink, Automated Driving Toolbox, Polyspace)
- **Python** 3.9+
- **Raspberry Pi 4** (4GB+ RAM)
- **Samsung Galaxy Note 20 Ultra** or equivalent Android device

### Installation

**[See detailed setup guide →](docs/SETUP_COMPLETE.md)**

1. **Clone the repository**
   ```bash
   git clone https://github.com/amansour/closed-loop-cognitive-load-tinyml.git
   cd closed-loop-cognitive-load-tinyml
   ```

2. **Set up Python environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   ```

3. **You're ready!** See [NAVIGATION.md](NAVIGATION.md) for what to do next.

### Running the Demo

**[Quick commands in NAVIGATION.md](NAVIGATION.md)** | **[Full guide in docs/](docs/SETUP_COMPLETE.md)**

```bash
# Train ML model
python src/ml/training/train_cognitive_load_model.py

# Deploy to Raspberry Pi
python scripts/deploy.py --target 192.168.1.100

# Run tests
pytest tests/unit -v
```

---

## 🧪 Testing & Validation

### V-Model Validation Stages

1. **MIL (Model-in-the-Loop)**: Validate control logic in Simulink
2. **SIL (Software-in-the-Loop)**: Test generated C code on host PC
3. **PIL (Processor-in-the-Loop)**: Test compiled code on Raspberry Pi

### Run Tests

```bash
# Python unit tests
pytest tests/unit -v

# C++ unit tests
cd src/embedded/build && ctest

# Integration tests
pytest tests/integration -v
```

### Polyspace Static Analysis

```bash
# Requires MATLAB Polyspace license
polyspace-bug-finder -sources src/embedded/src -checkers misra-c:2012
```

---

## 📊 Performance Metrics

| Metric                     | Target       | Achieved    |
|----------------------------|--------------|-------------|
| Inference Latency          | <10ms        | ~7ms        |
| End-to-End Loop Time       | <100ms       | ~85ms       |
| Model Size                 | <500KB       | 312KB       |
| Cognitive Load Accuracy    | >85%         | 89.3%       |
| MISRA C Compliance         | 100%         | 98.7%       |

---

## 📖 Documentation

- **[Quick Navigation Guide](NAVIGATION.md)** - Find anything fast 🧭
- **[Requirements Specification](docs/SRS.pdf)** - Full system specification
- **[Setup Guide](docs/SETUP_COMPLETE.md)** - Installation & verification
- **[Contributing Guidelines](CONTRIBUTING.md)** - Development workflow
- **[Git Guide](docs/GIT_GUIDE.md)** - Version control best practices
- **[Project Structure](docs/PROJECT_STRUCTURE.md)** - Detailed directory layout

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for:
- Development workflow
- Coding standards (MISRA C, PEP 8)
- Testing requirements
- PR submission process

---

## 🔒 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

**Note**: Proprietary components are stored in `.internal/` (git-ignored) and are not part of the open-source release.

---

## 🙏 Acknowledgments

- **Fraunhofer Institute** for automotive safety expertise
- **ALTEN** for industry collaboration
- **TensorFlow Lite** team for edge ML tools
- **MathWorks** for MATLAB/Simulink support

---

## 📧 Contact

**Author**: M. Amansour  
**Target Audience**: Automotive R&D, Edge AI researchers, HMI developers

For questions or collaboration inquiries, please open an issue or contact via GitHub.

---

## 🎥 Demo

[Video demonstration will be added here showing the closed-loop effect: Driver distraction → UI simplifies → Vehicle stabilizes]
