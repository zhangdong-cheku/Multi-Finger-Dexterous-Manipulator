# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

## [v1.3.0] - 2026-12-18

### AISCAD `.scadz` 物理运动仿真与完善方案落地 / AISCAD Physics Simulation & Engineering Upgrade
- **AISCAD 原生 `.scadz` 与物理仿真 GIF**：为全部参数化 CAD 资产添加 `.scadz` 工程包，并构建多部件刚体物理仿真总装 [`aiscad/Dexterous_Hand_AISCAD_Sim.scadz`](./aiscad/Dexterous_Hand_AISCAD_Sim.scadz)，在 AISCAD Studio 0.2.1 (`Rapier3D`) 实测通过并录制动态仿真 [`aiscad/dexterous_hand_aiscad_sim.gif`](./aiscad/dexterous_hand_aiscad_sim.gif)。
- 新增跨平台 10 通道 + 五指联动上位机控制面板 [`sdk/hand_gui.py`](./sdk/hand_gui.py)（支持真机串口与无硬件 Dry-Run 预览）及固件-SDK 手势一致性自动校验单测。
- 新增含远端指节 `mimic` 耦合关节的完整五指模型 [`urdf/dexterous_hand.urdf`](./urdf/dexterous_hand.urdf)（可直接加载至 Isaac Sim / PyBullet / RViz2）。
- 渲染导出 [`cad_parametric/stl/mg90s_calibration_jig.stl`](./cad_parametric/stl/mg90s_calibration_jig.stl)，并在 CI 中新增 `dexterous_hand_v2.ino` (`esp32s3`) 自动编译。

## [v1.2.0] - 2026-12-18

### 深度代码优化、参数化设计与全套工程方案 / Code, Design & Turnkey Solution Upgrade
- **代码优化**：新增全 10 舵机五指非阻塞优化主固件 [`控制代码/5.十舵机五指优化固件/dexterous_hand_v2/dexterous_hand_v2.ino`](./控制代码/5.十舵机五指优化固件/dexterous_hand_v2/dexterous_hand_v2.ino)：解决原版 `4.串口10舵机五指最终` 实际仅驱动 CH0/CH1 两路舵机的限制，完整驱动 PCA9685 全部 10 通道，采用 `100 Hz` 非阻塞插补、错峰上电归中（降低启动浪涌）、软限位保护（`10°~170°`）及 5 套预设手势（`OPEN`/`FIST`/`PINCH`/`POINT`/`OK`），并 100% 兼容旧版 `MODE1`/`MODE2`/`THUMB:`/`LR:`。
- **代码优化**：新增 Python 灵巧手协议与手势库 [`sdk/hand_controller.py`](./sdk/hand_controller.py) 与 3 项单元测试 [`tests/test_hand_controller.py`](./tests/test_hand_controller.py)。
- **设计优化**：新增兼容 `AISCAD` 的参数化模型 `cad_parametric/mg90s_calibration_jig.scad` 与工程设计优化报告 `docs/DESIGN_OPTIMIZATION.md`。
- **中英文系统说明与全套方案**：新增 `docs/SYSTEM_SPEC_ZH.md`、`docs/SYSTEM_SPEC_EN.md`、`docs/FULL_SOLUTION_ZH.md`、`docs/FULL_SOLUTION_EN.md` 及机读 `BOM/BOM.csv`。

## [v1.1.0] - 2026-12-18

### 整理与升级 / Repository Upgrade & Standardization
- 清理误提交的 SolidWorks 锁文件（`STEP/~$hand_finger_2dof_SW.SLDASM`）、空文件（`说明.txt`）及与解压目录 100% 重复的冗余压缩包（`1.Hand_ISAAC_SIM.SLDASM.7z`，释放约 3.4 MB）。
- 全新升级中英文双语文档（`README.md` / `README_EN.md`），补充 9 项完整 BOM 清单、SolidWorks / STEP / NVIDIA Isaac Sim 模型说明及 ESP32-S3 + PCA9685 10 舵机串口控制协议。
- 新增 `控制代码/README.md`、`CONTRIBUTING.md`、`CHANGELOG.md`、`.gitignore`、`.gitattributes` 与 `.github/ISSUE_TEMPLATE/`。

## [v1.0.0] - 2025-12 / 2026-01

### 首次开源发布 / Initial Open-Source Release
- 完成 **多指灵巧操作手 (Multi-Finger Dexterous Manipulator)** 初始版本开源归档与基础文档发布。
