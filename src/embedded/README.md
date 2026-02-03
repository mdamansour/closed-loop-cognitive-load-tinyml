# Embedded C/C++ Source Code

This directory contains the embedded C/C++ code for the Raspberry Pi ECU Node.

## Structure

```
embedded/
├── src/              # Source files (.c, .cpp)
├── include/          # Header files (.h, .hpp)
├── lib/              # External libraries (TFLite Micro, etc.)
├── tests/            # Unit tests
├── CMakeLists.txt    # Build configuration
└── README.md         # This file
```

## Building

```bash
mkdir build && cd build
cmake ..
make
```

## Coding Standards

- **MISRA C:2012** compliance required
- Analyze with Polyspace before committing
- Use consistent naming (snake_case for C, PascalCase for C++ classes)
- Maximum function complexity: 15
- Comment all public APIs

## Key Components

- **Inference Engine**: TensorFlow Lite Micro integration
- **CAN Interface**: Vehicle dynamics communication
- **Sensor Handler**: UDP receiver for Galaxy Note data
- **Control Loop**: Real-time cognitive load mitigation logic

## Testing

Run unit tests:
```bash
cd build
ctest
```

## Deployment

Cross-compile for Raspberry Pi:
```bash
cmake -DCMAKE_TOOLCHAIN_FILE=../cmake/rpi-toolchain.cmake ..
make
```
