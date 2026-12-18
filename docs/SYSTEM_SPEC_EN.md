# Multi-Finger Dexterous Manipulator — System Technical Specification (English)

[中文系统说明](./SYSTEM_SPEC_ZH.md) | [Complete Turnkey Solution](./FULL_SOLUTION_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Back to README](../README_EN.md)

---

## 1. System Scope & Architecture

**Multi-Finger Dexterous Manipulator (`Multi-Finger-Dexterous-Manipulator`)** is an open-source robotics module in the **MOOC2.AI · ZhangGong Garage** ecosystem (License: `MIT`).

```mermaid
flowchart TB
    MECH["Mechanical Layer<br/>SolidWorks / STEP / STL / Parametric .scad"] --> ACT["Actuation & Sensing Layer<br/>Motors / Servos / Encoders / Cameras"]
    ACT --> MCU["Embedded Firmware Layer<br/>ESP32 / ESP32-S3 / Mega2560 + Failsafes"]
    MCU <-->|"Serial / BLE / Wi-Fi UDP"| SDK["Host SDK & Testing Layer<br/>sdk/hand_controller.py + pytest Suite"]
    SDK --> ECO["MOOC2.AI Ecosystem<br/>AISCAD Simulation / Teleop / Full-Body Integration"]
```

## 2. Mechanical Subsystem Specification

- **Structure & Kinematics**: 5-finger 10-DOF bionic hand (2× MG90S differential pushrods per finger) using M2 ball-joint linkages, Ø2×10 / Ø2×16 mm pivot pins, and 6×8 mm bushings; includes SolidWorks, 11 printable `.STEP` parts, and NVIDIA Isaac Sim model.
- **Parametric CAD Add-on**: [`cad_parametric/mg90s_calibration_jig.scad`](../cad_parametric/mg90s_calibration_jig.scad) (5-bay MG90S 90-degree centering fixture for zero-calibration before horn installation)
- **Fabrication Profile**: `PLA+ / PETG | 0.4 mm 喷嘴 | 层高 0.12~0.16 mm（指节精细件）| 3~4 层壁 | 40% 填充 | 直接导入 STEP 切片`

## 3. Electrical & Power Subsystem

- **Electronics & Power Budget**: ESP32-S3 (`SDA=GPIO14`, `SCL=GPIO15`) → PCA9685 (`0x40`, `50 Hz`, CH `0–9`) → 10× metal-gear `MG90S`; dedicated `5V ≥ 5A` PSU on PCA9685 `V+` with common GND.
- **Grounding & Protection**: Always power high-current actuators from a dedicated DC rail sharing a single-point common GND with the microcontroller. Use a current-limited bench PSU during initial bring-up.

## 4. Communication Protocol & Software Stack

- **Protocol Specification**: USB Serial `115200 bps`: gestures (`OPEN`, `FIST`, `PINCH`, `POINT`, `OK`, `HOME`), per-finger `F<0-4>:<deg>`, per-channel `S<0-9>:<deg>`, 10-channel frame `ALL:<a0>,...,<a9>`, `STATUS`, plus legacy `MODE1`/`MODE2`/`THUMB:`/`LR:`.
- **Reference Python SDK**: [`sdk/hand_controller.py`](../sdk/hand_controller.py)
- **Automated Test Suite**: [`tests/test_hand_controller.py`](../tests/test_hand_controller.py) (`pytest` verified offline)

## 5. Safety Interlocks & Troubleshooting

| Symptom | Likely Cause | Corrective Action |
|---|---|---|
| MCU resets during motion | Power rail brownout or missing common GND | Use dedicated high-current PSU + bulk low-ESR capacitor on power bus |
| Mechanical binding or backlash | Printer tolerance shrinkage or missing grease | Tune clearance in `.scad` per [DESIGN_OPTIMIZATION.md](./DESIGN_OPTIMIZATION.md) and apply NLGI #0 grease |
| Serial / BLE / UDP timeout | Baud/subnet mismatch or missing 2.4GHz Wi-Fi | Verify `115200 bps` / 2.4GHz SSID; firmware & SDK include disconnect failsafes & soft limits |
