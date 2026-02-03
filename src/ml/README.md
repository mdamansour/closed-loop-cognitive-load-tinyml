# Machine Learning Source Code

This directory contains Python code for training, evaluating, and exporting the cognitive load estimation model.

## Structure

```
ml/
├── data_preprocessing/    # Feature extraction, normalization
├── models/                # Model architectures
├── training/              # Training scripts
├── evaluation/            # Metrics, validation
├── export/                # TFLite conversion
├── notebooks/             # Jupyter notebooks for exploration
└── utils/                 # Helper functions
```

## Quick Start

### Setup Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Train Model

```bash
python training/train_cognitive_load_model.py --config config/training_config.yaml
```

### Export to TFLite

```bash
python export/export_to_tflite.py --model models/trained/best_model.h5 --output models/tflite/cognitive_load.tflite
```

## Model Architecture

- Input: Windowed driver behavior features (steering entropy, reaction time, etc.)
- Architecture: Lightweight Random Forest or Quantized Neural Network
- Output: 3-class cognitive load prediction (LOW/MEDIUM/HIGH)
- Target: <10ms inference latency on Raspberry Pi

## Data Pipeline

1. **Raw Data**: Collected from Galaxy Note 20 Ultra (IMU, touch events)
2. **Feature Extraction**: Statistical features over sliding windows
3. **Normalization**: Z-score or min-max scaling
4. **Training**: Stratified K-fold cross-validation
5. **Export**: Quantized TFLite model for edge deployment

## Evaluation Metrics

- Accuracy, Precision, Recall, F1-Score (per class)
- Confusion Matrix
- Inference latency benchmarks
- Model size (target: <500KB)
