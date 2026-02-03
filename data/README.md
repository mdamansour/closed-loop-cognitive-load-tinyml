# Data Directory

This directory contains datasets for training, validation, and testing.

## ⚠️ Important

**Most data files are git-ignored** to prevent repository bloat. Only sample data and documentation are versioned.

## Structure

```
data/
├── raw/              # Raw sensor data (CSV, MAT, binary)
├── processed/        # Preprocessed features (NPY, NPZ)
├── calibration/      # Calibration datasets
└── README.md         # This file
```

## Data Collection

### Sensor Data Format

Raw data from Samsung Galaxy Note 20 Ultra (JSON over UDP):

```json
{
  "timestamp": 1234567890123,
  "accel_x": 0.15,
  "accel_y": -0.03,
  "accel_z": 9.81,
  "gyro_x": 0.01,
  "gyro_y": 0.02,
  "gyro_z": -0.05,
  "touch_event": "tap",
  "touch_latency_ms": 450
}
```

### Cognitive Load Labels

Data should be labeled with ground truth cognitive load:
- `0`: LOW
- `1`: MEDIUM
- `2`: HIGH

Labels established via n-back task calibration or expert annotation.

## Feature Engineering

Extracted features (computed over sliding windows):
- Steering Reversal Rate (SRR)
- Steering Entropy (Shannon)
- Acceleration Variance
- Touch Interaction Latency
- Lane Position Deviation

See `src/ml/data_preprocessing/` for implementation.

## Data Privacy

**DO NOT** commit personal or sensitive data:
- Raw video/audio recordings
- Participant identifiers
- Location data
- Any PII (Personally Identifiable Information)

Use anonymization before sharing datasets.

## Sample Data

Small sample datasets for testing are included:
- `raw/sample_low_load.csv`: Baseline driving
- `raw/sample_high_load.csv`: N-back task + complex navigation
- `processed/test_features.npy`: Preprocessed features

## Using Git LFS (Optional)

For large datasets that need version control:

```bash
git lfs install
git lfs track "data/**/*.csv"
git lfs track "data/**/*.mat"
git add .gitattributes
```

## Data Acquisition Tools

Use `scripts/data_collection.py` for manual data recording:

```bash
python scripts/data_collection.py \
    --duration 300 \
    --output data/raw/session_$(date +%Y%m%d_%H%M%S).csv \
    --participant P001 \
    --condition high_load
```

## Citation

If using this dataset structure in publications, please cite:

```bibtex
@misc{amansour2026cogload,
  author = {Amansour, M.},
  title = {Closed-Loop Cognitive Load Mitigation Dataset},
  year = {2026},
  publisher = {GitHub},
  url = {https://github.com/amansour/closed-loop-cognitive-load-tinyml}
}
```
