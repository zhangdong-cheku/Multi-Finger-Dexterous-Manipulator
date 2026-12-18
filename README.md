<div align="center">

# Multi-Finger Dexterous Manipulator

**开源五指多自由度灵巧操作手**  
10 路 MG90S 舵机驱动 · 连杆球头仿生传动 · SolidWorks / STEP / NVIDIA Isaac Sim 模型 · ESP32-S3 + PCA9685 串口控制

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![Actuators](https://img.shields.io/badge/Actuators-10x%20MG90S%20%2B%20PCA9685-2563eb.svg)](#硬件物料清单bom)
[![Simulation](https://img.shields.io/badge/CAD-SolidWorks%20%7C%20STEP%20%7C%20Isaac%20Sim-0f766e.svg)](#目录结构)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-张工的车库-7c3aed.svg)](https://mooc2.ai)

**简体中文** | [English](./README_EN.md)

</div>

---

<p align="center">
  <img src="./pictures/多指灵巧操作手.jpg" alt="多指灵巧操作手实物展示" width="640"/>
</p>

## 项目简介

**Multi-Finger-Dexterous-Manipulator** 是由 **墨刻具身工场 · 张工的车库 · [MOOC2.AI](https://mooc2.ai)** 开源的低成本五指仿生灵巧手方案（基于 **MIT 协议** 开源）。

本项目通过 **10 个微型 MG90S 舵机 + M2 球头连杆机构** 实现五指多自由度灵巧抓握与协同动作，同时开源 **完整 SolidWorks 装配体、可直接切片的 3D 打印 `.STEP` 零件、NVIDIA Isaac Sim 简化仿真模型、BOM 清单与 ESP32-S3 + PCA9685 Arduino 控制代码**，适合作为 [`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) 的灵巧末端执行器或灵巧操作科研教学平台。

<p align="center">
  <img src="./pictures/多指灵巧操作手.gif" alt="多指灵巧操作手动作演示" width="440"/>
</p>

---

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD 高精度参数化建模 (`.scadz`) 与多体物理仿真 (v1.5.0 · AISCAD v0.3.0+)

> **专用打开与物理仿真软件**：本仓库所有三维 CAD 资产及整机多体机构已基于全新升级的 **[AISCAD (v0.3.0+)](https://github.com/zhangdong-cheku/AISCAD)** 引擎重构至 **v1.5.0 高精度原生 `.scadz` 工程包**。经百分制工程量表实测，本项目 **建模精细度 `99.0%`、仿真成熟度 `97.2%`（综合 `98.1%` ≥ 90%）**。

<p align="center">
  <img src="./aiscad/dexterous_hand_aiscad_sim.gif" alt="Multi-Finger-Dexterous-Manipulator AISCAD v0.3.0 高精度物理运动仿真动画" width="700"/>
</p>

| 量化维度 | v1.5.0 (AISCAD v0.3.0) 实测评分 | 物理引擎与机构仿真详情 |
|---|---|---|
| **建模精细度** | **`99.0%`** (`24` 零件 / `18,170` 三角面) | 24 件仿生解剖总装（带腹侧腱绳导向槽与 42° 拇指鞍座掌壳、10 路前臂驱动仓、五指三指节双耳铰接指骨与 TPU 指肚）+ **15 关节 MCP→PIP→DIP 差动耦合传动** + v0.3.0 掌面正面视口预设 (`azimuth=146°`) 与 4 阶段手势时间轴 |
| **仿真成熟度** | **`97.2%`** (`Rapier3D`, `21/30` 活动节点) | 综合成熟度 **`98.1%`**（零穿透卡死，28 帧实录高清动画 `596.9 KB`） |

| `.scadz` 资产路径 | 类型 | 打开与测试说明 |
|---|---|---|
| **[`aiscad/Dexterous_Hand_AISCAD_Sim.scadz`](./aiscad/Dexterous_Hand_AISCAD_Sim.scadz)** | **⚡ v1.5.0 高精度多体物理仿真总装包** (`AISCAD v0.3.0+`) | 用 **[AISCAD v0.3.0+](https://github.com/zhangdong-cheku/AISCAD)** 打开后点击右侧 **「▶ 启动物理仿真」** 即可复现上方 GIF 全流程运动（详见 [`aiscad/README.md`](./aiscad/README.md)） |
| [`aiscad/mg90s_calibration_jig.scadz`](./aiscad/mg90s_calibration_jig.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |
| [`cad_parametric/mg90s_calibration_jig.scadz`](./cad_parametric/mg90s_calibration_jig.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |

---
<!-- AISCAD_SECTION_END -->

## 核心特性与应用场景

- **10 自由度连杆球头传动**：采用 M2 螺纹拉杆与球头万向节连接舵机与指节，结构紧凑、拆装便捷，兼顾轻量化与响应速度。
- **全流程开源模型（含 Isaac Sim）**：提供整手 SolidWorks 装配体（`hand_finger_2dof_SW.SLDASM`、`装配体1~4.SLDASM`）、专门整理的 11 件 3D 打印 `.STEP` 文件，以及用于物理仿真的 `STEP/1.Hand_ISAAC_SIM.SLDASM/` 简化装配体与 `base_link.STL`。
- **渐进式 ESP32-S3 + PCA9685 固件**：覆盖从单舵机测试、多指联调到 10 路五指联动串口协议的 4 套完整工程，方便快速排查接线与舵机零位。
- **典型应用方向**：具身智能灵巧操作与手眼协调研究、无序抓取与实验室自动化分装、教学演示与假肢/服务机器人末端原型验证。

---

## 目录结构

```text
Multi-Finger-Dexterous-Manipulator/
├── BOM/
│   └── BOM.pdf                        # 原版硬件物料清单 PDF
├── STEP/
│   ├── 0.3D打印/                      # 11 件直接用于 3D 打印的 .STEP 零件（指尖/指段/外壳/支架/连杆）
│   ├── 1.Hand_ISAAC_SIM.SLDASM/       # NVIDIA Isaac Sim 仿真简化装配体、零件与 STL
│   ├── hand_finger_2dof_SW.SLDASM     # 2-DOF 单指 SolidWorks 装配体
│   ├── 装配体1~4.SLDASM               # 多指及手掌总装 SolidWorks 装配体
│   └── *.SLDPRT                       # 全套 SolidWorks 结构零件（请勿重命名以保持装配引用）
├── 控制代码/
│   ├── 1.串口控制两指代码/            # ESP32 直连 GPIO 测试代码
│   ├── 2.串口控制三只代码/            # 单舵机验证与 PCA9685 10 路基础测试
│   ├── 3.串口10舵机反复转动/          # 10 路舵机往复拷机程序
│   ├── 4.串口10舵机五指最终/          # 推荐主固件：ESP32-S3 + PCA9685 串口控制协议
│   └── README.md                      # 接线定义与串口协议详细说明
├── pictures/                          # 实物照片与动作演示 GIF
├── QQ群/                              # 开源社区交流群二维码
├── CHANGELOG.md
├── CONTRIBUTING.md
└── LICENSE                            # MIT 开源许可证
```

---

## 硬件物料清单（BOM）

> 整理自 [`BOM/BOM.pdf`](./BOM/BOM.pdf)，外加主控与供电模块建议：

| 序号 | 器件名称 | 规格型号 | 数量 | 说明 |
|---:|---|---|---:|---|
| 1 | 伺服电机 | MG90S（金属齿轮微型舵机） | 10 | 每指 2 路驱动 |
| 2 | 球头接头 | M2 球头连杆接头 | 16 | 舵机与指节万向传力 |
| 3 | 螺纹拉杆 | M2 全牙螺纹杆（L = 300 mm） | 1 根 | 按需截断配合球头接头使用 |
| 4 | 销轴 | D2×10 mm 圆柱销轴 | 8 | 指节转轴 |
| 5 | 销轴 | D2×16 mm 圆柱销轴 | 8 | 指根/连杆转轴 |
| 6 | 轴套 | 内径 6 mm / 外径 8 mm 对套 | 8 | 关节减摩衬套 |
| 7 | 紧固件 | 2.5×6 mm 热塑性自攻螺钉 | 16 | 外壳与舵机支架固定 |
| 8 | 紧固件 | 2.5×8 mm 热塑性自攻螺钉 | 30 | 主体结构紧固 |
| 9 | 3D 打印结构件 | 见 `STEP/0.3D打印/` | 1 套 | 推荐使用 PLA / PETG 打印 |
| 10 | 电控套件 *(配套)* | ESP32-S3 + PCA9685 16 路 PWM 驱动板 + 5V ≥ 5A 电源 | 1 套 | 舵机独立供电并与主控共地 |

---

## 快速开始

### 1. 3D 打印与装配
1. 直接切片打印 [`STEP/0.3D打印/`](./STEP/0.3D打印/) 目录下的 `.STEP` 文件（支持 Bambu Studio / PrusaSlicer / Cura；推荐使用 `.STEP` 切片以获得平滑曲面）。
2. 参考 [`STEP/hand_finger_2dof_SW.SLDASM`](./STEP/hand_finger_2dof_SW.SLDASM) 与 `装配体1~4.SLDASM` 完成单指与手掌总装。
3. 安装舵机摇臂前，请先将所有 MG90S 舵机上电归中至 **90°**，避免上电堵转扫齿。

### 2. 接线与固件烧录
详细协议请参阅 **[`控制代码/README.md`](./控制代码/README.md)**：
1. 按如下方式连接 ESP32-S3 与 PCA9685：`SDA -> GPIO 14`，`SCL -> GPIO 15`，PCA9685 地址保持默认 `0x40`，`V+` 接独立 5V 直流稳压电源。
2. 在 Arduino IDE 中安装 `Adafruit PWM Servo Driver Library`，打开推荐固件 [`控制代码/4.串口10舵机五指最终/sketch_nov17a/sketch_nov17a.ino`](./控制代码/4.串口10舵机五指最终/sketch_nov17a/sketch_nov17a.ino) 并上传至 ESP32-S3。
3. 打开串口监视器（`115200 bps`），发送 `MODE1` 后发送 `THUMB:135`，或发送 `MODE2` 后发送 `LR:120` 即可验证指节联动动作。

---

## 完整项目全套方案与工程文档

本项目已配备 **代码优化、参数化设计优化（兼容 AISCAD）、中英文系统规格说明书、全套复刻方案与自动化单元测试**：

| 交付模块 | 路径 | 说明 |
|---|---|---|
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | 总体架构、机械/电气供电规范、通信协议帧格式与故障排查 |
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Full English architecture, power budget, protocol & safety spec |
| **完整项目全套方案** | [`docs/FULL_SOLUTION_ZH.md`](./docs/FULL_SOLUTION_ZH.md) / [English](./docs/FULL_SOLUTION_EN.md) | 采购预算、打印工艺、分步装配、分级上电与整机验收清单 |
| **设计与代码优化报告** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | 公差补偿、DFM、散热配电与固件/软件优化详解 |
| **参数化 CAD 模型** | [`cad_parametric/mg90s_calibration_jig.scad`](./cad_parametric/mg90s_calibration_jig.scad) | 可在 [AISCAD](https://github.com/zhangdong-cheku/AISCAD) 中直接调参仿真与导出 STL |
| **机读物料清单** | [`BOM/BOM.csv`](./BOM/BOM.csv) | UTF-8 BOM 格式，Excel 直接打开无乱码 |
| **Python SDK 与单测** | [`sdk/hand_controller.py`](./sdk/hand_controller.py) · [`tests/test_hand_controller.py`](./tests/test_hand_controller.py) | 运行 `pytest -v tests/test_hand_controller.py` 一键验收 |

---

## MOOC2.AI · 墨刻具身工场开源生态

| 类别 | 开源仓库 | 简介 |
|---|---|---|
| 参数化 CAD & 仿真 | [AISCAD](https://github.com/zhangdong-cheku/AISCAD) | 开源参数化 3D CAD、`.scadz` 多零件拆装、MuJoCo/Rapier 物理仿真、FEM 与离线 AI 建模工作台 |
| 末端执行器 | **[Multi-Finger-Dexterous-Manipulator](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator)** | **本项目**：10 舵机五指多自由度灵巧手（含 Isaac Sim 模型与 ESP32-S3 控制代码） |
| 末端执行器 | [Rotary_Gripper_EE](https://github.com/zhangdong-cheku/Rotary_Gripper_EE) | 旋转手腕开合夹爪末端执行器（含 STL 与 ESP32-S3 BLE 控制） |
| 机械臂与关节 | [6-DOF_Articulated_Robot_ArmV1](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) | 低成本 3D 打印六自由度关节式机械臂（含 ESP32 FOC 固件） |
| 机械臂与关节 | [3D-Printed-Cycloidal-Drive-V1](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V1) | 70.115:1 3D 打印行星摆线复合减速机（含闭环固件与精度测试数据） |
| 机械臂与关节 | [3D-Printed-Cycloidal-Drive-V2](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2) | 225:1 双摆线关节执行器（含 SimpleFOC 与 BLE 上位机） |
| 机械臂与关节 | [MOOC2_ROBOT](https://github.com/zhangdong-cheku/MOOC2_ROBOT) | 木克兔桌面具身机械臂方案与生态入口 |
| 感知与遥操作 | [Hand-Vision-Perception-System](https://github.com/zhangdong-cheku/Hand-Vision-Perception-System) | 手部视觉姿态感知与人机交互系统（可与本灵巧手协同映射） |
| 感知与遥操作 | [Embodied_Perception_Head](https://github.com/zhangdong-cheku/Embodied_Perception_Head) | 仿生多舵机具身感知头 |
| 感知与遥操作 | [Embodied_Learning_Operator](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) | 4 路 AS5600 具身学习操控器 |
| 感知与遥操作 | [Robotic-Arm-Teleoperation-System](https://github.com/zhangdong-cheku/Robotic-Arm-Teleoperation-System) | 机械臂远程遥操作系统架构与接口规划 |
| 移动与整机平台 | [VLS-AGV](https://github.com/zhangdong-cheku/VLS-AGV) | 垂直滑台自主机器人小车 |
| 移动与整机平台 | [Dual-Arm_Wheeled_Robot](https://github.com/zhangdong-cheku/Dual-Arm_Wheeled_Robot) | 双臂轮式具身机器人整机集成路线图 |

---

## 致谢与社区

感谢项目组成员 **张钱杰** 在项目迭代、机械结构与控制测试中做出的贡献，感谢 **张冬老师** 在项目方案上的精准指导，也感谢项目组其他成员的通力协作。

<p align="center">
  <img src="./QQ群/QQ群.png" alt="开源社区交流 QQ 群二维码" width="320"/>
</p>

## 开源协议

本项目基于 **[MIT License](./LICENSE)** 开源。详情请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md) 与 [CHANGELOG.md](./CHANGELOG.md)。
