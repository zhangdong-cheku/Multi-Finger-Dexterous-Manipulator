# 多指灵巧操作手 — 系统技术规格说明书（中文）

[English System Specification](./SYSTEM_SPEC_EN.md) | [完整项目全套方案](./FULL_SOLUTION_ZH.md) | [设计优化指南](./DESIGN_OPTIMIZATION.md) | [返回主页](../README.md)

---

## 1. 系统定位与总体架构

**多指灵巧操作手 (`Multi-Finger-Dexterous-Manipulator`)** 是 **MOOC2.AI · 墨刻具身工场 · 张工的车库** 开源具身机器人硬件与软件生态的核心组成模块（开源协议：`MIT`）。

```mermaid
flowchart TB
    MECH["机械与结构层<br/>SolidWorks / STEP / STL / 参数化 .scad"] --> ACT["执行与传感层<br/>电机 / 舵机 / 编码器 / 视觉模组"]
    ACT --> MCU["嵌入式控制层<br/>ESP32 / ESP32-S3 / Mega2560 闭环与安全保护"]
    MCU <-->|"串口 / BLE / Wi-Fi UDP"| SDK["上位机与 SDK 层<br/>sdk/hand_controller.py + pytest 测试套件"]
    SDK --> ECO["MOOC2.AI 具身生态<br/>AISCAD 仿真 / 遥操作 / 整机集成"]
```

## 2. 机械子系统规范

- **结构与运动学参数**：五指 10 自由度（每指 2 路 MG90S 舵机差动拉杆传动），采用 M2 球头连杆、Ø2×10 / Ø2×16 圆柱销轴与 6×8 mm 轴套；同步提供 SolidWorks 总装、11 件 3D 打印 `.STEP` 与 NVIDIA Isaac Sim 简化模型。
- **参数化设计优化件**：[`cad_parametric/mg90s_calibration_jig.scad`](../cad_parametric/mg90s_calibration_jig.scad)（5 槽 MG90S 舵机批量 90° 归中校准治具（装配摇臂前防止偏心堵转扫齿））
- **制造与切片工艺**：PLA+ / PETG | 0.4 mm 喷嘴 | 层高 0.12~0.16 mm（指节精细件）| 3~4 层壁 | 40% 填充 | 直接导入 STEP 切片

## 3. 电气与供电系统规范

- **核心电控与配电**：ESP32-S3（`SDA=GPIO14`, `SCL=GPIO15`）→ PCA9685（`0x40`, `50 Hz`, 通道 `0~9`）→ 10× `MG90S` 金属齿轮舵机；独立 `5V / ≥5A` 直流电源接 PCA9685 `V+` 端子并与 ESP32-S3 共地（10 舵机满载堵转峰值可达 `6A~7A`，故固件采用每步 2° 错峰平滑插补）。
- **共地与保护规范**：所有执行器动力电源（5V/12V/15V/24V）均须独立供电并与主控逻辑地单点共地；调试阶段优先使用带过流限流保护的直流稳压电源。

## 4. 通信协议与软件栈规范

- **通信协议**：USB 串口 `115200 bps`：手势 `OPEN` / `FIST` / `PINCH` / `POINT` / `OK` / `HOME`；单指 `F<0-4>:<角度>`；单通道 `S<0-9>:<角度>`；10 路同步帧 `ALL:<a0>,...,<a9>`；状态查询 `STATUS`；兼容旧协议 `MODE1`/`MODE2`/`THUMB:`/`LR:`。
- **核心 Python SDK**：[`sdk/hand_controller.py`](../sdk/hand_controller.py)
- **自动化验证套件**：[`tests/test_hand_controller.py`](../tests/test_hand_controller.py)（通过 `pytest` 离线验证核心算法、协议编解码与安全限幅逻辑）

## 5. 安全联锁与故障排查

| 故障现象 | 常见原因 | 排查与解决措施 |
|---|---|---|
| 上电无响应或频繁复位 | 动力电源压降过大或未共地 | 检查独立供电电流裕量并在电源入口并联大容量低 ESR 滤波电容 |
| 机构卡滞、异响或背隙偏大 | 3D 打印孔径收缩、未涂润滑脂或偏心组装 | 按 [设计优化指南](./DESIGN_OPTIMIZATION.md) 调整 `.scad` 间隙并涂抹虎头 0# 润滑脂 |
| 无线/串口断连或误动作 | 波特率不匹配、Wi-Fi 非 2.4GHz 或未设安全限位 | 核对 115200 bps / 2.4GHz 网络；固件与 SDK 均已内置断连保护与软限位 |
