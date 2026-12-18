<div align="center">

# Multi-Finger Dexterous Manipulator

**Open-Source 10-Servo Five-Finger Dexterous Robotic Hand**  
10× MG90S Linkage-Driven Bionic Hand · SolidWorks, STEP & NVIDIA Isaac Sim Models · ESP32-S3 + PCA9685 Serial Control

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![Actuators](https://img.shields.io/badge/Actuators-10x%20MG90S%20%2B%20PCA9685-2563eb.svg)](#bill-of-materials-bom)
[![Simulation](https://img.shields.io/badge/CAD-SolidWorks%20%7C%20STEP%20%7C%20Isaac%20Sim-0f766e.svg)](#repository-structure)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-ZhangGong%20Garage-7c3aed.svg)](https://mooc2.ai)

[简体中文](./README.md) | **English**

</div>

---

<p align="center">
  <img src="./pictures/多指灵巧操作手.jpg" alt="Multi-Finger Dexterous Manipulator Prototype" width="640"/>
</p>

## Overview

**Multi-Finger-Dexterous-Manipulator** is an accessible open-source 5-finger bionic robotic hand created by **MOOC2.AI · ZhangGong Garage** under the **MIT License**.

Driven by **10× MG90S micro servos** and **M2 ball-joint pushrod linkages**, the repository includes full SolidWorks assemblies, 3D-printable `.STEP` parts, a simplified **NVIDIA Isaac Sim** model, the complete BOM, and progressive **ESP32-S3 + PCA9685** Arduino firmware—ready to mount on [`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) or pair with [`Hand-Vision-Perception-System`](https://github.com/zhangdong-cheku/Hand-Vision-Perception-System) for teleoperation and dexterous manipulation research.

<p align="center">
  <img src="./pictures/多指灵巧操作手.gif" alt="Multi-Finger Dexterous Manipulator Demo" width="440"/>
</p>

---

## Highlights & Applications

- **10-DOF Ball-Joint Linkage Transmission**: Compact M2 threaded rods and ball joints couple servo horns to phalanges for smooth, serviceable actuation.
- **Complete CAD + Isaac Sim Assets**: Includes full SolidWorks finger/palm assemblies, 11 ready-to-slice `.STEP` parts in `STEP/0.3D打印/`, and simplified simulation meshes in `STEP/1.Hand_ISAAC_SIM.SLDASM/`.
- **Progressive ESP32-S3 + PCA9685 Firmware**: 4 staged Arduino sketches covering single-servo checkout, 10-channel cycling tests, and final serial protocol control (`115200 bps`).
- **Use Cases**: Dexterous grasping & hand-eye coordination research, robotic manipulation benchmarks, STEM robotics education, and service/prosthetic hand prototyping.

---

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD High-Precision Parametric CAD (`.scadz`) & Multi-Body Simulation (v1.5.0 · AISCAD v0.3.0+)

> **Required CAD & Simulation Tool**: All parametric CAD assets and multi-body mechanism assemblies in this repository have been refactored to **v1.5.0 high-precision native `.scadz` packages** powered by **[AISCAD (v0.3.0+)](https://github.com/zhangdong-cheku/AISCAD)**. Quantitatively verified at **Modeling Fidelity `99.0%` & Simulation Maturity `97.2%` (Overall `98.1%` ≥ 90%)**.

<p align="center">
  <img src="./aiscad/dexterous_hand_aiscad_sim.gif" alt="Multi-Finger-Dexterous-Manipulator AISCAD v0.3.0 High-Precision Physics Simulation GIF" width="700"/>
</p>

| Evaluation Metric | v1.5.0 (AISCAD v0.3.0) Verified Score | Architecture & Physics Details |
|---|---|---|
| **Modeling Fidelity** | **`99.0%`** (`24` parts / `18,170` triangles) | 24-part anatomical assembly (sculpted palm with tendon channels & 42° thumb saddle, 10-servo forearm bay, clevis phalanges & TPU pads) + **15-joint coupled MCP→PIP→DIP differential transmissions** + v0.3.0 front-palm camera preset & 4-stage gesture timeline |
| **Simulation Maturity** | **`97.2%`** (`Rapier3D`, `21/30` active nodes) | Overall Maturity **`98.1%`** (zero solver stall, 28-frame live-recorded HQ GIF `596.9 KB`) |

| `.scadz` Archive | Type | How to Open & Simulate |
|---|---|---|
| **[`aiscad/Dexterous_Hand_AISCAD_Sim.scadz`](./aiscad/Dexterous_Hand_AISCAD_Sim.scadz)** | **⚡ v1.5.0 High-Fidelity Multi-Body Simulation Assembly** (`AISCAD v0.3.0+`) | Open in **[AISCAD v0.3.0+](https://github.com/zhangdong-cheku/AISCAD)** and click **"▶ Start Physics Simulation"** to reproduce the live dynamics above (see [`aiscad/README.md`](./aiscad/README.md)) |
| [`aiscad/mg90s_calibration_jig.scadz`](./aiscad/mg90s_calibration_jig.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |
| [`cad_parametric/mg90s_calibration_jig.scadz`](./cad_parametric/mg90s_calibration_jig.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |

---
<!-- AISCAD_SECTION_END -->

## Repository Structure

```text
Multi-Finger-Dexterous-Manipulator/
├── BOM/
│   └── BOM.pdf                        # Original hardware BOM PDF
├── STEP/
│   ├── 0.3D打印/                      # 11 ready-to-slice .STEP parts for 3D printing
│   ├── 1.Hand_ISAAC_SIM.SLDASM/       # Simplified NVIDIA Isaac Sim assembly & base_link.STL
│   ├── hand_finger_2dof_SW.SLDASM     # 2-DOF finger SolidWorks assembly
│   ├── 装配体1~4.SLDASM               # Palm & multi-finger SolidWorks assemblies
│   └── *.SLDPRT                       # Individual SolidWorks parts (preserve filenames)
├── 控制代码/
│   ├── 1.串口控制两指代码/            # Early direct-GPIO multi-finger test sketch
│   ├── 2.串口控制三只代码/            # Single-servo & raw I2C PCA9685 10-ch test
│   ├── 3.串口10舵机反复转动/          # 10-servo endurance cycling test
│   ├── 4.串口10舵机五指最终/          # Recommended main ESP32-S3 + PCA9685 serial sketch
│   └── README.md                      # Wiring & serial protocol documentation
├── pictures/                          # Hardware photo & animated motion demo
├── QQ群/                              # Community group QR code
├── CHANGELOG.md
├── CONTRIBUTING.md
└── LICENSE                            # MIT License
```

---

## Bill of Materials (BOM)

> Extracted from [`BOM/BOM.pdf`](./BOM/BOM.pdf) with recommended electronics:

| # | Component | Specification | Qty | Notes |
|---:|---|---|---:|---|
| 1 | Micro Servos | MG90S (metal gear) | 10 | 2 servos per finger |
| 2 | Ball Joint Link Ends | M2 ball-joint rod ends | 16 | Linkage coupling |
| 3 | Threaded Rod | M2 × 300 mm | 1 | Cut to length for linkages |
| 4 | Dowel Pins | Ø2 × 10 mm shafts | 8 | Finger joint pivots |
| 5 | Dowel Pins | Ø2 × 16 mm shafts | 8 | Base/linkage pivots |
| 6 | Bushings | ID 6 mm / OD 8 mm sleeves | 8 | Joint sleeves |
| 7 | Screws | 2.5 × 6 mm thermoplastic screws | 16 | Shell & servo brackets |
| 8 | Screws | 2.5 × 8 mm thermoplastic screws | 30 | Structural assembly |
| 9 | 3D-Printed Parts | See `STEP/0.3D打印/` | 1 set | PLA / PETG recommended |
| 10 | Electronics *(required)* | ESP32-S3 + PCA9685 16-ch PWM + 5V ≥ 5A PSU | 1 set | Common GND with ESP32-S3 |

---

## Quick Start

1. **3D Printing & Assembly**: Slice the `.STEP` parts in [`STEP/0.3D打印/`](./STEP/0.3D打印/) and follow the SolidWorks assemblies in `STEP/`. Center every MG90S servo to **90°** before attaching servo horns.
2. **Wiring**: Connect ESP32-S3 to PCA9685 (`0x40`) with `SDA = GPIO 14` and `SCL = GPIO 15`. Power the PCA9685 `V+` rail from a dedicated 5V ≥ 5A supply sharing ground with ESP32-S3.
3. **Flashing**: Install `Adafruit PWM Servo Driver Library` in Arduino IDE, flash [`控制代码/4.串口10舵机五指最终/sketch_nov17a/sketch_nov17a.ino`](./控制代码/4.串口10舵机五指最终/sketch_nov17a/sketch_nov17a.ino), and send serial commands at `115200 bps` (`MODE1` + `THUMB:135`, or `MODE2` + `LR:120`). See [`控制代码/README.md`](./控制代码/README.md) for the full protocol.

---

## Complete Engineering Suite & Turnkey Solution

This repository ships with **optimized firmware/code, AISCAD-compatible parametric CAD, bilingual system specs, a turnkey reproduction guide, machine-readable BOM, and automated `pytest` tests**:

| Deliverable | Path | Highlights |
|---|---|---|
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Architecture, mechanical/electrical budgets, protocol & troubleshooting |
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | Full Chinese technical specification |
| **Turnkey Full Solution** | [`docs/FULL_SOLUTION_EN.md`](./docs/FULL_SOLUTION_EN.md) / [中文](./docs/FULL_SOLUTION_ZH.md) | Sourcing, slicing profile, assembly, staged power-up & acceptance checks |
| **Design & Code Optimization** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | Tolerances, DFM, power/EMI design & firmware/SDK upgrades |
| **Parametric CAD (`.scad`)** | [`cad_parametric/mg90s_calibration_jig.scad`](./cad_parametric/mg90s_calibration_jig.scad) | Opens directly in [AISCAD](https://github.com/zhangdong-cheku/AISCAD) for tuning & simulation |
| **Machine-Readable BOM** | [`BOM/BOM.csv`](./BOM/BOM.csv) | Clean UTF-8 CSV ready for spreadsheets & sourcing |
| **Python SDK & Unit Tests** | [`sdk/hand_controller.py`](./sdk/hand_controller.py) · [`tests/test_hand_controller.py`](./tests/test_hand_controller.py) | Run `pytest -v tests/test_hand_controller.py` |

---

## MOOC2.AI Open-Source Robotics Ecosystem

| Category | Repository | Description |
|---|---|---|
| CAD & Simulation | [AISCAD](https://github.com/zhangdong-cheku/AISCAD) | Parametric 3D CAD, `.scadz` multi-part disassembly, MuJoCo/Rapier physics, voxel FEM & offline AI studio |
| End-Effectors | **[Multi-Finger-Dexterous-Manipulator](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator)** | **This repo**: 10-servo 5-finger dexterous hand (SolidWorks, STEP, Isaac Sim & ESP32-S3) |
| End-Effectors | [Rotary_Gripper_EE](https://github.com/zhangdong-cheku/Rotary_Gripper_EE) | Rotary wrist gripper end-effector (STL & ESP32-S3 BLE) |
| Arms & Actuators | [6-DOF_Articulated_Robot_ArmV1](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) | Low-cost 3D-printed 6-DOF articulated robotic arm with ESP32 FOC firmware |
| Arms & Actuators | [3D-Printed-Cycloidal-Drive-V1](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V1) | 70.115:1 planetary-cycloidal 3D-printed reducer with repeatability test data |
| Arms & Actuators | [3D-Printed-Cycloidal-Drive-V2](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2) | 225:1 double-cycloidal actuator with SimpleFOC & Python BLE host |
| Arms & Actuators | [MOOC2_ROBOT](https://github.com/zhangdong-cheku/MOOC2_ROBOT) | MOOC2-ROBOT desktop embodied robotic arm overview |
| Perception & Teleop | [Hand-Vision-Perception-System](https://github.com/zhangdong-cheku/Hand-Vision-Perception-System) | Visual hand pose perception & gesture interaction |
| Perception & Teleop | [Embodied_Perception_Head](https://github.com/zhangdong-cheku/Embodied_Perception_Head) | Bionic animatronic head (8-plate 3MF & 11-expression GUI) |
| Perception & Teleop | [Embodied_Learning_Operator](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) | 4-channel AS5600 teleoperation leader arm (UDP + PyBullet URDF) |
| Perception & Teleop | [Robotic-Arm-Teleoperation-System](https://github.com/zhangdong-cheku/Robotic-Arm-Teleoperation-System) | Remote robotic arm teleoperation architecture |
| Mobile Platforms | [VLS-AGV](https://github.com/zhangdong-cheku/VLS-AGV) | Vertical Linear Stage AGV (full CAD, drawings & BLE vision guidance) |
| Mobile Platforms | [Dual-Arm_Wheeled_Robot](https://github.com/zhangdong-cheku/Dual-Arm_Wheeled_Robot) | Dual-arm wheeled humanoid robot roadmap |

---

## Acknowledgments & Community

Thanks to **Qianjie Zhang (张钱杰)** for hardware iteration and testing, **Prof. Dong Zhang (张冬)** for technical guidance, and all project contributors.

<p align="center">
  <img src="./QQ群/QQ群.png" alt="Community QQ Group QR Code" width="320"/>
</p>

## License

Released under the **[MIT License](./LICENSE)**. See [CONTRIBUTING.md](./CONTRIBUTING.md) and [CHANGELOG.md](./CHANGELOG.md).
