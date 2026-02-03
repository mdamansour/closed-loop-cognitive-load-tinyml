# Sensor Node (Samsung Galaxy Note 20 Ultra)

This directory contains code for the Android sensor application that streams driver behavior data.

## Overview

The Galaxy Note 20 Ultra serves dual purposes:
1. **Steering Wheel Simulator**: Uses IMU (accelerometer/gyroscope) to capture steering input
2. **Driver Monitor**: Tracks touch interaction timing and patterns

## Structure

```
sensor/
├── android_app/          # Android Studio project (Java/Kotlin)
├── python_bridge/        # Python UDP receiver for testing
├── calibration/          # Sensor calibration scripts
└── README.md             # This file
```

## Data Streaming

### Protocol
- **Transport**: UDP over Wi-Fi
- **Port**: 5005 (configurable)
- **Format**: JSON payloads
- **Frequency**: 50 Hz (20ms intervals)

### Payload Example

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

## Android App Development

### Requirements
- Android Studio Hedgehog or later
- Min SDK: 28 (Android 9.0)
- Target SDK: 34 (Android 14)

### Building

1. Open `android_app/` in Android Studio
2. Sync Gradle dependencies
3. Connect Galaxy Note via USB or deploy wirelessly
4. Click Run (Shift+F10)

### Permissions Required
- `android.permission.INTERNET`
- `android.permission.ACCESS_WIFI_STATE`
- Sensor access (automatically granted for IMU)

## Testing with Python Bridge

Receive sensor data on PC:

```bash
cd python_bridge
python udp_receiver.py --port 5005
```

## Calibration

Before first use, calibrate the IMU:

1. Place device on flat surface
2. Run calibration app mode
3. Record bias offsets
4. Apply corrections in streaming code

## Network Configuration

Both Pi and Galaxy must be on the same network:
- **Pi IP**: 192.168.1.100 (static recommended)
- **Galaxy**: DHCP or static
- **Firewall**: Allow UDP on port 5005

## Power Management

To prevent Android from throttling sensors:
- Disable battery optimization for the app
- Use wakelock during data streaming
- Consider USB tethering for power
