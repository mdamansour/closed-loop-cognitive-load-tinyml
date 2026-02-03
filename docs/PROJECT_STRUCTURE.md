# Project Structure Overview

```
closed-loop-cognitive-load-tinyml/
│
├── .github/                      # GitHub Actions, issue templates (future)
│
├── .internal/                    # PROPRIETARY/CONFIDENTIAL (git-ignored)
│   ├── partner_docs/             # NDA-protected documentation
│   ├── credentials/              # API keys, certificates
│   └── experimental/             # Non-public experiments
│
├── config/                       # Configuration files
│   ├── training_config.yaml      # ML training hyperparameters
│   ├── deployment_config.yaml    # Pi deployment settings
│   └── hardware_mapping.json     # GPIO, CAN, network configs
│
├── data/                         # Data files (mostly git-ignored)
│   ├── raw/                      # Raw sensor data
│   │   └── README.md             # Data collection documentation
│   ├── processed/                # Preprocessed features
│   └── calibration/              # Calibration datasets
│
├── docs/                         # Documentation
│   ├── SRS.tex                   # Requirements Specification
│   ├── architecture/             # System architecture diagrams
│   ├── api/                      # Generated API docs
│   └── user_manual/              # End-user documentation
│
├── hardware/                     # Hardware specifications
│   ├── schematics/               # Wiring diagrams
│   ├── bom.csv                   # Bill of Materials
│   └── setup_guide.md            # Hardware setup instructions
│
├── models/                       # Trained ML models
│   ├── trained/                  # Full models (.h5, .pkl)
│   ├── tflite/                   # TFLite optimized models
│   └── benchmarks/               # Performance metrics
│
├── scripts/                      # Utility scripts
│   ├── setup_pi.sh               # Raspberry Pi initial setup
│   ├── deploy.py                 # Deployment automation
│   ├── data_collection.py        # Manual data collection tool
│   └── benchmark.py              # Performance benchmarking
│
├── src/                          # Source code
│   ├── embedded/                 # C/C++ for Raspberry Pi
│   │   ├── src/                  # Implementation files
│   │   ├── include/              # Header files
│   │   ├── lib/                  # Third-party libraries
│   │   ├── tests/                # Unit tests
│   │   └── CMakeLists.txt        # Build configuration
│   │
│   ├── matlab/                   # MATLAB/Simulink models
│   │   ├── models/               # .slx files
│   │   ├── scripts/              # .m scripts
│   │   ├── code_generation/      # Generated C code
│   │   └── tests/                # MIL/SIL/PIL tests
│   │
│   ├── ml/                       # Python ML code
│   │   ├── data_preprocessing/   # Feature extraction
│   │   ├── models/               # Model architectures
│   │   ├── training/             # Training loops
│   │   ├── evaluation/           # Metrics, validation
│   │   ├── export/               # TFLite conversion
│   │   └── utils/                # Helpers
│   │
│   └── sensor/                   # Sensor node (Android)
│       ├── android_app/          # Android Studio project
│       ├── python_bridge/        # Testing receiver
│       └── calibration/          # Sensor calibration
│
├── tests/                        # Integration & system tests
│   ├── integration/              # Cross-component tests
│   ├── system/                   # End-to-end tests
│   └── fixtures/                 # Test data
│
├── .editorconfig                 # Editor configuration
├── .gitignore                    # Git ignore rules
├── CONTRIBUTING.md               # Contribution guidelines
├── LICENSE                       # Project license
├── README.md                     # Project overview
└── requirements.txt              # Python dependencies
```

## Key Principles

### 1. Separation of Concerns
- **Public** code in main directories
- **Proprietary** code in `.internal/` (git-ignored)
- **Generated** artifacts in `build/`, `codegen/` (git-ignored)

### 2. Technology Silos
Each major technology has its own directory:
- `src/embedded/` → C/C++
- `src/matlab/` → MATLAB/Simulink
- `src/ml/` → Python/TensorFlow
- `src/sensor/` → Android

### 3. Reproducibility
- All configurations in `config/`
- Dependencies clearly documented
- Setup scripts in `scripts/`

### 4. Testing Pyramid
- Unit tests alongside source code
- Integration tests in `tests/integration/`
- System/PIL tests in `tests/system/`

## Quick Navigation

| Task                          | Location                               |
|-------------------------------|----------------------------------------|
| Read requirements             | `docs/SRS.tex`                         |
| Train ML model                | `src/ml/training/`                     |
| Deploy to Raspberry Pi        | `scripts/deploy.py`                    |
| Edit vehicle simulation       | `src/matlab/models/vehicle_plant.slx`  |
| Configure hardware            | `config/hardware_mapping.json`         |
| Run integration tests         | `tests/integration/`                   |
| View trained models           | `models/tflite/`                       |

## Workspace Setup Checklist

- [ ] Python venv created: `python -m venv venv`
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] MATLAB path configured
- [ ] Git LFS initialized (for large models)
- [ ] `.internal/` directory created for proprietary work
- [ ] Pre-commit hooks installed (optional)
