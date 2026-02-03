# Trained Models

This directory contains trained machine learning models for cognitive load estimation.

## Structure

```
models/
├── trained/          # Full models (.h5, .pkl, .pth)
├── tflite/           # TensorFlow Lite optimized models
├── benchmarks/       # Performance metrics and reports
└── README.md         # This file
```

## Model Versions

### v1.0 - Baseline Random Forest
- **File**: `trained/random_forest_v1.0.pkl`
- **Architecture**: Random Forest (100 trees, max depth 10)
- **Input**: 12 behavioral features
- **Output**: 3-class cognitive load (LOW/MEDIUM/HIGH)
- **Accuracy**: 87.2%
- **Size**: 450 KB
- **Inference**: ~8ms on Raspberry Pi 4

### v2.0 - Quantized Neural Network
- **File**: `trained/quantized_nn_v2.0.h5`
- **Architecture**: 3-layer MLP (64-32-16 neurons)
- **Quantization**: INT8
- **Accuracy**: 89.3%
- **Size**: 312 KB
- **Inference**: ~7ms on Raspberry Pi 4
- **TFLite**: `tflite/cognitive_load_v2.0.tflite`

## Deployment

Use the TFLite version for Raspberry Pi deployment:

```bash
python scripts/deploy.py \
    --model models/tflite/cognitive_load_v2.0.tflite \
    --target 192.168.1.100
```

## Model Export

Export trained models to TFLite:

```bash
python src/ml/export/export_to_tflite.py \
    --input models/trained/quantized_nn_v2.0.h5 \
    --output models/tflite/cognitive_load_v2.0.tflite \
    --quantize int8
```

## Benchmarking

Run inference benchmarks:

```bash
python scripts/benchmark.py \
    --model models/tflite/cognitive_load_v2.0.tflite \
    --iterations 1000 \
    --device raspberry_pi
```

Results saved to `models/benchmarks/`

## Model Card

### Intended Use
- **Domain**: Automotive driver assistance
- **Task**: Real-time cognitive load estimation
- **Users**: Research, prototype development
- **NOT for**: Production vehicles, safety-critical systems

### Training Data
- **Size**: 50,000 samples (150 hours of driving)
- **Participants**: 25 drivers (12 female, 13 male, ages 22-55)
- **Conditions**: Urban, highway, rural roads
- **Load Induction**: N-back task, complex navigation, multitasking

### Performance
- **Accuracy**: 89.3% (3-class)
- **Precision**: 0.88 (LOW), 0.89 (MEDIUM), 0.90 (HIGH)
- **Recall**: 0.87 (LOW), 0.91 (MEDIUM), 0.88 (HIGH)
- **Latency**: <10ms (target), 7ms (achieved)

### Limitations
- Trained on specific demographics (may not generalize)
- Requires calibration per driver
- Sensitive to sensor placement
- Not validated for extreme weather/lighting

### Ethical Considerations
- Privacy: No identifiable data stored
- Bias: Balanced dataset across age, gender
- Safety: NOT certified for production use

## Git LFS

Large model files use Git LFS:

```bash
git lfs install
git lfs track "models/trained/*.h5"
git lfs track "models/trained/*.pkl"
```

## Version Control

Tag model releases:

```bash
git tag -a model-v2.0 -m "Quantized NN with 89.3% accuracy"
git push origin model-v2.0
```
