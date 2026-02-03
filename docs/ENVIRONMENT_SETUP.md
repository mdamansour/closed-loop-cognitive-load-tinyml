# Development Environment Setup Guide

This guide explains how to configure your workspace so **all applications** (MATLAB, Python, C++, Android Studio) can work together effectively.

---

## 🎯 Core Concept: Shared Project Structure

All tools work on the **same project folder** but use different subdirectories:

```
closed-loop-cognitive-load-tinyml/  ← ROOT (shared by all tools)
│
├── src/
│   ├── matlab/      ← MATLAB works here
│   ├── ml/          ← Python works here
│   ├── embedded/    ← C++ compiler works here
│   └── sensor/      ← Android Studio works here
│
├── config/          ← Shared configs (all tools read these)
├── data/            ← Shared datasets
└── models/          ← Shared ML models
```

**Key Principle**: Each tool has its **own directory** but shares data through `config/`, `data/`, and `models/`.

---

## 1️⃣ MATLAB/Simulink Setup

### Initial Configuration

1. **Add Project to MATLAB Path**

   Open MATLAB and run:
   ```matlab
   cd 'd:\Mega\Professinoal\Amansour\GitHub\closed-loop-cognitive-load-tinyml'
   addpath(genpath('src/matlab'))
   addpath(genpath('config'))
   savepath  % Save permanently
   ```

2. **Set Working Directory**
   ```matlab
   cd('src/matlab')
   ```

3. **Configure Simulink Project** (Optional but recommended)

   In MATLAB Command Window:
   ```matlab
   % Create Simulink Project
   proj = simulinkproject('src/matlab');
   
   % Add folders to path
   addPath(proj, 'models');
   addPath(proj, 'scripts');
   addPath(proj, 'functions');
   ```

### Project File Structure for MATLAB

```
src/matlab/
├── models/               ← Your .slx files go here
│   ├── vehicle_plant.slx
│   ├── controller.slx
│   └── pil_validation.slx
│
├── scripts/              ← MATLAB .m scripts
│   ├── run_simulation.m
│   └── analyze_results.m
│
├── functions/            ← Reusable functions
│   └── calculate_entropy.m
│
├── data_dictionaries/    ← Simulink data dictionaries
└── code_generation/      ← Generated C code (auto-created)
```

### Reading Shared Config in MATLAB

```matlab
% Read YAML config (requires YAML toolbox or custom parser)
config = jsondecode(fileread('../../config/hardware_mapping.json'));

% Example: Get UDP port
udp_port = config.network.sensor_port;  % 5005

% Or use parameters directly in Simulink workspace
PI_IP = '192.168.1.100';
SENSOR_PORT = 5005;
```

### Accessing Shared Data

```matlab
% Load data from shared data folder
sensor_data = readtable('../../data/raw/sample_driving.csv');

% Load trained model
model = importTFLiteModel('../../models/tflite/cognitive_load.tflite');
```

### Code Generation Settings

For PIL validation, configure embedded target:

```matlab
% In model settings (Ctrl+E), or via script:
set_param('vehicle_controller', 'SystemTargetFile', 'ert.tlc');
set_param('vehicle_controller', 'GenerateReport', 'on');
set_param('vehicle_controller', 'TargetLang', 'C');

% Generate code
slbuild('vehicle_controller');

% Generated code goes to: src/matlab/code_generation/
```

---

## 2️⃣ Python Environment Setup

### One-Time Setup

1. **Create Virtual Environment** (in project root)
   ```powershell
   cd "d:\Mega\Professinoal\Amansour\GitHub\closed-loop-cognitive-load-tinyml"
   python -m venv venv
   ```

2. **Activate Environment**
   ```powershell
   venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

### VS Code Python Configuration

Create/edit `.vscode/settings.json`:

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/venv/Scripts/python.exe",
  "python.analysis.extraPaths": [
    "${workspaceFolder}/src/ml",
    "${workspaceFolder}/src/ml/models",
    "${workspaceFolder}/src/ml/utils"
  ],
  "python.testing.pytestEnabled": true,
  "python.testing.pytestArgs": [
    "tests"
  ],
  "python.formatting.provider": "black",
  "python.linting.enabled": true,
  "python.linting.flake8Enabled": true,
  "editor.formatOnSave": true
}
```

### Project Structure for Python

```
src/ml/
├── training/             ← Training scripts
│   └── train_model.py
│
├── models/               ← Model architectures
│   └── cognitive_load_nn.py
│
├── data_preprocessing/   ← Feature extraction
│   └── extract_features.py
│
├── utils/                ← Helper functions
│   └── data_loader.py
│
└── export/               ← TFLite conversion
    └── export_to_tflite.py
```

### Using Shared Config in Python

```python
import yaml
import json
from pathlib import Path

# Project root
PROJECT_ROOT = Path(__file__).parent.parent.parent

# Read YAML config
with open(PROJECT_ROOT / 'config' / 'training_config.yaml') as f:
    config = yaml.safe_load(f)

# Read JSON config
with open(PROJECT_ROOT / 'config' / 'hardware_mapping.json') as f:
    hw_config = json.load(f)

# Access shared data
data_path = PROJECT_ROOT / 'data' / 'raw' / 'driving_session.csv'
model_path = PROJECT_ROOT / 'models' / 'trained' / 'model.h5'
```

### Running Python Scripts

Always run from project root:

```powershell
# Activate environment first
venv\Scripts\activate

# Run training (from project root)
python src/ml/training/train_model.py

# Run with config
python src/ml/training/train_model.py --config config/training_config.yaml
```

---

## 3️⃣ C/C++ Embedded Development

### Visual Studio Setup

1. **Open Folder** in Visual Studio
   - File → Open → Folder
   - Navigate to: `d:\Mega\Professinoal\Amansour\GitHub\closed-loop-cognitive-load-tinyml`

2. **CMake Configuration**

   Create `src/embedded/CMakeLists.txt`:
   ```cmake
   cmake_minimum_required(VERSION 3.15)
   project(CognitiveLoadECU)
   
   set(CMAKE_C_STANDARD 11)
   set(CMAKE_CXX_STANDARD 17)
   
   # Include directories
   include_directories(include)
   include_directories(lib/tflite-micro)
   
   # Source files
   file(GLOB SOURCES "src/*.c" "src/*.cpp")
   
   # Executable
   add_executable(ecu_node ${SOURCES})
   
   # Libraries
   target_link_libraries(ecu_node tensorflow-lite)
   ```

3. **Build Configuration** (`src/embedded/build/`)
   ```powershell
   cd src/embedded
   mkdir build
   cd build
   
   # For Windows (local testing)
   cmake ..
   cmake --build .
   
   # For Raspberry Pi (cross-compile)
   cmake -DCMAKE_TOOLCHAIN_FILE=../cmake/rpi-toolchain.cmake ..
   make
   ```

### Project Structure for C/C++

```
src/embedded/
├── src/                  ← Implementation files
│   ├── main.cpp
│   ├── inference.cpp
│   └── udp_comm.cpp
│
├── include/              ← Header files
│   ├── inference.h
│   └── udp_comm.h
│
├── lib/                  ← Third-party libraries
│   └── tflite-micro/
│
├── build/                ← Build output (git-ignored)
└── CMakeLists.txt
```

### Reading Shared Config in C++

```cpp
#include <json.hpp>  // nlohmann/json
#include <fstream>

// Load hardware config
std::ifstream config_file("../../config/hardware_mapping.json");
nlohmann::json config = nlohmann::json::parse(config_file);

// Get network settings
std::string pi_ip = config["network"]["pi_ip"];
int sensor_port = config["network"]["sensor_port"];
```

### Loading Shared Model

```cpp
#include "tensorflow/lite/micro/micro_interpreter.h"

// Load TFLite model from shared models folder
const char* model_path = "../../models/tflite/cognitive_load.tflite";

// Load model file
std::ifstream model_file(model_path, std::ios::binary);
// ... TFLite initialization
```

---

## 4️⃣ Android Studio Setup (Sensor App)

### Project Setup

1. **Open Existing Project**
   - Android Studio → Open
   - Navigate to: `d:\Mega\Professinoal\Amansour\GitHub\closed-loop-cognitive-load-tinyml\src\sensor\android_app`

2. **Gradle Configuration**

   Edit `build.gradle` (app level):
   ```gradle
   android {
       compileSdk 34
       
       defaultConfig {
           applicationId "com.amansour.cogload.sensor"
           minSdk 28
           targetSdk 34
           
           // Load config from shared config folder
           def configFile = file('../../../config/hardware_mapping.json')
           def config = new groovy.json.JsonSlurper().parseText(configFile.text)
           
           buildConfigField "String", "PI_IP", "\"${config.network.pi_ip}\""
           buildConfigField "int", "SENSOR_PORT", "${config.network.sensor_port}"
       }
   }
   ```

3. **Access Build Config in Code**

   ```java
   // Automatically generated from gradle
   String piIp = BuildConfig.PI_IP;  // "192.168.1.100"
   int port = BuildConfig.SENSOR_PORT;  // 5005
   ```

### Project Structure for Android

```
src/sensor/android_app/
├── app/
│   ├── src/
│   │   ├── main/
│   │   │   ├── java/          ← Java/Kotlin code
│   │   │   ├── res/           ← UI resources
│   │   │   └── AndroidManifest.xml
│   │   └── test/
│   └── build.gradle
├── gradle/
└── build.gradle
```

### Sharing Data with Other Apps

Android app streams to Pi, which logs to shared data folder:

```java
// Send sensor data to Raspberry Pi
DatagramSocket socket = new DatagramSocket();
InetAddress address = InetAddress.getByName(BuildConfig.PI_IP);

JSONObject data = new JSONObject();
data.put("timestamp", System.currentTimeMillis());
data.put("accel_x", accelX);
data.put("accel_y", accelY);

byte[] buffer = data.toString().getBytes();
DatagramPacket packet = new DatagramPacket(
    buffer, buffer.length, address, BuildConfig.SENSOR_PORT
);
socket.send(packet);
```

---

## 5️⃣ Workspace-Wide Configuration

### VS Code Workspace Settings

Create `.vscode/settings.json` in project root:

```json
{
  "files.exclude": {
    "**/__pycache__": true,
    "**/*.pyc": true,
    "**/*.aux": true,
    "**/*.log": true,
    "**/build": true,
    "**/venv": true,
    "**/.internal": true
  },
  
  "files.associations": {
    "*.m": "matlab",
    "*.slx": "simulink"
  },
  
  "editor.formatOnSave": true,
  
  "python.defaultInterpreterPath": "${workspaceFolder}/venv/Scripts/python.exe",
  
  "C_Cpp.default.configurationProvider": "ms-vscode.cmake-tools",
  
  "matlab.installPath": "C:/Program Files/MATLAB/R2023b"
}
```

### Shared Configuration Files

All apps read from `config/` folder:

#### `config/hardware_mapping.json`
```json
{
  "network": {
    "pi_ip": "192.168.1.100",
    "galaxy_ip": "192.168.1.50",
    "host_ip": "192.168.1.10",
    "sensor_port": 5005,
    "vehicle_state_port": 5006,
    "control_port": 5007,
    "logging_port": 5008
  },
  "sensors": {
    "sampling_rate_hz": 50,
    "imu_range": {
      "accel": 16,
      "gyro": 2000
    }
  },
  "model": {
    "path": "models/tflite/cognitive_load_v2.0.tflite",
    "input_size": 12,
    "output_classes": 3
  }
}
```

#### `config/training_config.yaml`
```yaml
model:
  architecture: "quantized_nn"
  layers: [64, 32, 16]
  dropout: 0.3

training:
  epochs: 100
  batch_size: 32
  learning_rate: 0.001
  validation_split: 0.2

data:
  window_size: 50  # 1 second at 50Hz
  overlap: 25
  features:
    - steering_entropy
    - reaction_time
    - lane_deviation
```

---

## 🔄 Typical Workflow: How Apps Work Together

### Step 1: Train Model (Python)
```powershell
venv\Scripts\activate
python src/ml/training/train_model.py
python src/ml/export/export_to_tflite.py
# → Outputs to: models/tflite/cognitive_load.tflite
```

### Step 2: Develop Simulink Model (MATLAB)
```matlab
cd src/matlab
open_system('models/vehicle_plant.slx')
% Configure to use model from: ../../models/tflite/
sim('vehicle_plant')
```

### Step 3: Build Embedded Code (C++)
```powershell
cd src/embedded/build
cmake ..
make
# Uses: ../../models/tflite/cognitive_load.tflite
```

### Step 4: Deploy to Raspberry Pi
```powershell
python scripts/deploy.py --target 192.168.1.100
# Copies:
# - src/embedded/build/ecu_node → Pi
# - models/tflite/*.tflite → Pi
# - config/*.json → Pi
```

### Step 5: Build Android App
- Open Android Studio → `src/sensor/android_app`
- Build → Make Project
- Run → Deploy to Galaxy Note
- App reads `config/hardware_mapping.json` for Pi IP

### Step 6: Run System
1. **Start Simulink**: Run vehicle simulation
2. **Start Pi**: `./ecu_node`
3. **Start Galaxy**: Launch sensor app
4. **Monitor**: Data logs to `data/raw/`

---

## 📦 Environment Variables (Optional)

Create `.env` in `.internal/credentials/` (git-ignored):

```bash
# Raspberry Pi
RPI_HOST=192.168.1.100
RPI_USER=pi
RPI_PASSWORD=your_password

# Network
WIFI_SSID=YourNetwork
WIFI_PASSWORD=your_wifi_password

# Paths (if tools not in PATH)
MATLAB_ROOT=C:/Program Files/MATLAB/R2023b
ANDROID_SDK=C:/Users/YourUser/AppData/Local/Android/Sdk
```

Load in Python:
```python
from dotenv import load_dotenv
load_dotenv('.internal/credentials/.env')
```

---

## ✅ Verification Checklist

### Python Environment
- [ ] `venv\Scripts\activate` works
- [ ] `pip list` shows tensorflow, numpy, etc.
- [ ] `python -c "import tensorflow; print(tensorflow.__version__)"` works

### MATLAB Environment
- [ ] Project path added: `path` shows `src/matlab`
- [ ] Can open models: `open_system('models/vehicle_plant.slx')`
- [ ] Can read config: `jsondecode(fileread('config/hardware_mapping.json'))`

### C++ Environment
- [ ] CMake configured: `cd src/embedded/build && cmake ..`
- [ ] Can build: `cmake --build .`
- [ ] Executable created: `ecu_node.exe` exists

### Android Environment
- [ ] Project opens in Android Studio
- [ ] Gradle sync successful
- [ ] BuildConfig has PI_IP constant

### Integration
- [ ] All apps can read `config/` files
- [ ] All apps can access `data/` and `models/`
- [ ] No path conflicts or missing dependencies

---

## 🆘 Troubleshooting

### "Module not found" in Python
```powershell
venv\Scripts\activate  # Make sure venv is active
pip install -r requirements.txt
```

### "Cannot find path" in MATLAB
```matlab
addpath(genpath('src/matlab'))
savepath
```

### CMake errors in C++
```powershell
# Clear cache and rebuild
rm -r src/embedded/build
mkdir src/embedded/build
cd src/embedded/build
cmake ..
```

### Android Gradle sync fails
- File → Invalidate Caches → Invalidate and Restart
- Update Gradle wrapper: `gradle wrapper --gradle-version 8.2`

---

**Next**: See [NAVIGATION.md](../NAVIGATION.md) for quick commands and workflow
