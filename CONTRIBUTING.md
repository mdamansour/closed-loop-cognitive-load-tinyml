# Contributing to Closed-Loop Cognitive Load Mitigation

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## Table of Contents
- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Coding Standards](#coding-standards)
- [Testing Requirements](#testing-requirements)
- [Submitting Changes](#submitting-changes)

## Code of Conduct

This project adheres to professional and respectful collaboration standards. Please:
- Be respectful and constructive in discussions
- Focus on technical merit
- Welcome diverse perspectives
- Maintain confidentiality of proprietary information

## Getting Started

### Prerequisites

1. **MATLAB** (R2023b or later) with toolboxes:
   - Simulink
   - Automated Driving Toolbox
   - Embedded Coder
   - Polyspace Bug Finder (recommended)

2. **Python** 3.9 or later
   ```bash
   python --version  # Should be 3.9+
   ```

3. **C/C++ Compiler**
   - GCC 9.0+ (Linux/Pi)
   - MSVC 2019+ (Windows)
   - ARM cross-compiler for Raspberry Pi

4. **Hardware** (for full testing)
   - Raspberry Pi 4 (4GB+ RAM)
   - Samsung Galaxy Note 20 Ultra or equivalent
   - USB touchscreen for Pi

### Initial Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/amansour/<repo-name>.git
   cd closed-loop-cognitive-load-tinyml
   ```

2. **Set up Python environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure MATLAB path**
   - Open MATLAB
   - Run: `addpath(genpath('src/matlab'))`
   - Save path

4. **Build embedded code** (optional)
   ```bash
   cd src/embedded
   mkdir build && cd build
   cmake ..
   make
   ```

## Development Workflow

### Branch Strategy

- `main`: Stable, production-ready code
- `develop`: Integration branch for features
- `feature/<name>`: Individual features
- `bugfix/<name>`: Bug fixes
- `release/<version>`: Release preparation

### Creating a Feature Branch

```bash
git checkout develop
git pull origin develop
git checkout -b feature/my-new-feature
```

### Making Changes

1. Make your changes in the appropriate directory
2. Test locally (see Testing Requirements)
3. Commit with clear messages (see Commit Guidelines)
4. Push and create a Pull Request

## Coding Standards

### Python (src/ml, scripts)

- **Style Guide**: PEP 8
- **Formatter**: Black (line length: 100)
- **Linter**: Flake8
- **Type Hints**: Required for public APIs

```python
def estimate_cognitive_load(features: np.ndarray) -> CognitiveLoadLevel:
    """
    Estimate cognitive load from behavioral features.
    
    Args:
        features: Normalized feature vector (shape: [n_features])
        
    Returns:
        Estimated cognitive load level (LOW/MEDIUM/HIGH)
    """
    # Implementation
```

Run checks:
```bash
black src/ml --check
flake8 src/ml
mypy src/ml
```

### C/C++ (src/embedded)

- **Standard**: C11 / C++17
- **Style Guide**: MISRA C:2012
- **Naming**: 
  - Functions: `snake_case`
  - Classes: `PascalCase`
  - Constants: `UPPER_CASE`
  - Private members: `m_member_name`

```c
/**
 * @brief Process sensor data and extract features
 * 
 * @param[in] raw_data Pointer to raw IMU data
 * @param[out] features Extracted feature vector
 * @return Status code (0 = success)
 */
int process_sensor_data(const sensor_data_t* raw_data, 
                       feature_vector_t* features);
```

**CRITICAL**: All embedded code must pass Polyspace analysis before merging.

### MATLAB/Simulink

- **Naming**: `camelCase` for variables, `PascalCase` for models
- **Documentation**: Help text for all functions
- **Model Standards**:
  - Enable signal dimension display
  - Use meaningful block names
  - Document assumptions in annotations
  - Set fixed-step solver for real-time models

```matlab
function steering_entropy = calculateSteeringEntropy(steering_angle_history)
% CALCULATESTEERINGENTROPY Compute entropy of steering behavior
%
%   entropy = calculateSteeringEntropy(steering_angle_history) calculates
%   the Shannon entropy of steering angle changes over a time window.
%
%   Inputs:
%       steering_angle_history - Vector of steering angles [rad]
%
%   Outputs:
%       steering_entropy - Entropy value [bits]
%
%   Example:
%       angles = [0.1, 0.15, 0.12, 0.18, 0.14];
%       entropy = calculateSteeringEntropy(angles);

    % Implementation
end
```

## Testing Requirements

### Unit Tests

**Python**: Use pytest
```bash
cd tests/unit
pytest test_feature_extraction.py -v
```

**C/C++**: Use Google Test or CTest
```bash
cd src/embedded/build
ctest --verbose
```

### Integration Tests

Test component interactions:
```bash
cd tests/integration
pytest test_end_to_end.py -v
```

### PIL Validation

Before merging features that affect control logic:
1. Run MIL tests in Simulink
2. Generate code and run SIL
3. Deploy to Pi and run PIL validation
4. Document results in PR

### Code Coverage

Aim for >80% coverage:
```bash
pytest --cov=src/ml --cov-report=html
```

## Submitting Changes

### Commit Guidelines

Format: `<type>(<scope>): <subject>`

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation only
- `style`: Code style (formatting, no logic change)
- `refactor`: Code restructuring
- `test`: Adding/updating tests
- `chore`: Build, CI, dependencies

**Examples**:
```
feat(ml): add LSTM-based cognitive load model
fix(embedded): resolve CAN buffer overflow
docs(matlab): update PIL setup instructions
test(sensor): add IMU calibration unit tests
```

### Pull Request Process

1. **Update documentation** if needed
2. **Run all tests** and ensure they pass
3. **Run static analysis** (Polyspace for C, linters for Python)
4. **Update CHANGELOG.md** with your changes
5. **Create PR** with clear description:
   - What problem does this solve?
   - How was it tested?
   - Any breaking changes?
   - Screenshots/videos for UI changes

6. **Request review** from maintainers
7. **Address feedback** promptly
8. Once approved, **squash and merge**

### PR Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Unit tests pass
- [ ] Integration tests pass
- [ ] Polyspace analysis clean (if C/C++)
- [ ] Manual testing completed

## Checklist
- [ ] Code follows project style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No new warnings
- [ ] CHANGELOG.md updated
```

## Questions?

For questions or clarifications:
- Open an issue with the `question` label
- Contact: [your-email@example.com]
- See documentation in `/docs`

## License

By contributing, you agree that your contributions will be licensed under the project's license.
