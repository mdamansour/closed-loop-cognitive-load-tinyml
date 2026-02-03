# Hardware Documentation

This directory contains hardware specifications, wiring diagrams, and setup guides.

## Contents

### Schematics
- **raspberry_pi_connections.pdf**: GPIO wiring for sensors, CAN, display
- **can_bus_topology.svg**: CAN network layout
- **power_supply.pdf**: Power distribution diagram

### Bill of Materials (BOM)

| Component                    | Quantity | Part Number      | Supplier   | Purpose |
|------------------------------|----------|------------------|------------|---------|
| Raspberry Pi 4 (4GB)         | 1        | RPI4-MODBP-4GB   | Element14  | ECU Node (inference + control) |
| Raspberry Pi Touchscreen 7"  | 1        | RPI-DISPLAY      | Official   | Adaptive HMI display |
| Samsung Galaxy Note 20 Ultra | 1        | SM-N986B         | Samsung    | Sensor node (IMU + driver monitor) |
| USB-C Power Supply (5V 3A)   | 2        | PSU-5V-3A        | Generic    | Power for Pi + Touchscreen |
| MicroSD Card (32GB Class 10) | 1        | SANDISK-32GB     | SanDisk    | Raspberry Pi OS + code |
| Wi-Fi Router                 | 1        | -                | Any        | Network communication |

### Setup Guide

See [setup_guide.md](setup_guide.md) for step-by-step hardware assembly and configuration.

## Hardware Architecture

**Simple 3-Component Setup** (No CAN bus - UDP/WiFi only)

```
┌────────────────────────────────────────────────────┐
│            Host PC (Development & Simulation)       │
│            - MATLAB/Simulink (Vehicle Plant)        │
│            - Python ML Training                     │
│            - Android Studio (Sensor App Dev)        │
└────────────────────┬───────────────────────────────┘
                     │ Wi-Fi Network (UDP/TCP)
                     │
        ┌────────────┴─────────────┐
        │                          │
┌───────▼──────────┐      ┌────────▼─────────────────┐
│  Raspberry Pi 4  │      │  Samsung Galaxy Note 20  │
│  (ECU Node)      │◄─────┤  (Sensor Node)           │
│                  │ UDP  │                          │
│ • TFLite Model   │      │ • IMU (Steering)         │
│ • Control Logic  │      │ • Touch Events           │
│ • Data Logging   │      │ • Driver Monitoring      │
└───────┬──────────┘      └──────────────────────────┘
        │
        │ DSI Ribbon Cable
        │
┌───────▼──────────┐
│  7" Touchscreen  │
│  (Adaptive HMI)  │
│                  │
│ • Load Display   │
│ • Simplified UI  │
└──────────────────┘
```

## Pin Mappings

### Raspberry Pi Connections

| Connection | Type | Purpose |
**All devices must be on the same WiFi network:**

| Device | IP Address | Type | Purpose |
|--------|-----------|------|---------|
| Raspberry Pi | 192.168.1.100 | Static | ECU Node |
| Galaxy Note | 192.168.1.50 | Static/DHCP | Sensor streaming |
| Host PC | 192.168.1.10 | Static | Simulink simulation |

**UDP Communication Ports:**
- **5005**: Sensor data (Galaxy → Pi) - IMU, touch events
- **5006**: Vehicle state (Simulink → Pi) - Speed, position, etc.
- **5007**: Control commands (Pi → Simulink) - Lane assist, throttle
- **5008**: Status/logging (Pi → PC) - Debug & monitoring

- **Raspberry Pi**: Static IP 192.168.1.100
- **Galaxy Note**: DHCP (ensure same subnet)
- **Host PC**: Static IP 192.168.1.10
- **UDP Ports**:
  - 5005: Sensor data (Galaxy → Pi)
  - 5006: Vehicle state (Simulink → Pi)
  - 5007: Control commands (Pi → Simulink)

## Safety Considerations

⚠️ **IMPORTANT**: This is a research prototype, NOT automotive-grade hardware.

- Do NOT use in real vehicles
- Ensure proper power supply ratings
- Use ESD protection when handling components
- Follow local regulations for wireless devices
- Implement emergency stop mechanisms in software
