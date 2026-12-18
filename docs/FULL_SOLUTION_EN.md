# Multi-Finger Dexterous Manipulator — Complete End-to-End Turnkey Project Solution

[中文全套方案](./FULL_SOLUTION_ZH.md) | [English System Spec](./SYSTEM_SPEC_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Machine-Readable BOM.csv](../BOM/BOM.csv)

---

## Phase 1: BOM Sourcing & Budget

- **Estimated Hardware Budget**: 约 ¥200 ~ ¥260（含全部 10 路舵机与电控）
- **Machine-Readable BOM**: [`../BOM/BOM.csv`](../BOM/BOM.csv)

| Category | Component | Specification | Qty | Ref Unit Price (CNY) | Notes |
|---|---|---|---:|---:|---|
| 执行器 | MG90S 金属齿轮舵机 | 180度 4.8~6V | 10 | ¥9.5 | 建议多备 2 颗 |
| 传动 | M2 球头连杆接头 | M2 螺纹 | 16 | ¥1.2 | 万向传力 |
| 传动 | M2 全牙螺纹杆 | L=300 mm | 1 | ¥3.0 | 按需裁切 |
| 轴系 | 圆柱销轴 | D2x10 mm x8 + D2x16 mm x8 | 16 | ¥0.5 | 指节铰链 |
| 轴系 | 减摩对套 | 内径6mm / 外径8mm | 8 | ¥1.0 | 关节衬套 |
| 紧固件 | 热塑性自攻螺钉 | 2.5x6 mm x16 + 2.5x8 mm x30 | 46 | ¥0.15 | 外壳与支架紧固 |
| 电控 | ESP32-S3 开发板 | USB-C | 1 | ¥28 | 主控制器 |
| 电控 | PCA9685 PWM 驱动板 | 16路 12-bit I2C | 1 | ¥12 | 地址 0x40 |
| 电源 | 5V 大电流稳压电源 | 5V 5A~10A + 1000uF电容 | 1 | ¥35 | 独立供舵机并共地 |

---

## Phase 2: 3D Printing, Fabrication & Parametric Tuning

1. Fabricate baseline mechanical parts from the repository's `.SLDPRT` / `.STEP` / `.STL` / `.3MF` files.
2. Open [`../cad_parametric/mg90s_calibration_jig.scad`](../cad_parametric/mg90s_calibration_jig.scad) in **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** or OpenSCAD to customize clearances/dimensions for your printer and export `.STL`.
3. **Recommended Print Profile**: `PLA+ / PETG | 0.4 mm 喷嘴 | 层高 0.12~0.16 mm（指节精细件）| 3~4 层壁 | 40% 填充 | 直接导入 STEP 切片`

---

## Phase 3: Mechanical Assembly & Lubrication

1. Press-fit brass heat-set inserts vertically at `240–260 °C` and allow full cooling before assembly.
2. Center every servo to `90°` under power **before** fastening horns; lubricate all cycloidal/gear meshes with NLGI #0 grease prior to closing housings.
3. Hand-verify full smooth range of motion with zero binding before energizing motors.

---

## Phase 4: Electrical Wiring & Staged Power-Up

- **Electrical Architecture**: ESP32-S3 (`SDA=GPIO14`, `SCL=GPIO15`) → PCA9685 (`0x40`, `50 Hz`, CH `0–9`) → 10× metal-gear `MG90S`; dedicated `5V ≥ 5A` PSU on PCA9685 `V+` with common GND.
- **Safe Bring-Up Sequence**:
  1. Continuity-check main power rails for shorts with power off.
  2. Power MCU over USB alone; flash firmware and verify sensor/serial telemetry.
  3. Enable a current-limited DC bench supply on the actuator bus and test each axis at low speed.

---

## Phase 5: Firmware Flashing, SDK & Automated Tests

1. Flash firmware per the main [README_EN.md](../README_EN.md), substituting your local Wi-Fi SSID/password or joint IDs.
2. Run offline automated verification tests:
   ```bash
   python -m pytest -v tests/test_hand_controller.py
   ```
3. Reference SDK module: [`../sdk/hand_controller.py`](../sdk/hand_controller.py)

---

## Phase 6: Commissioning & Acceptance Checklist

- [ ] 烧录 `dexterous_hand_v2.ino`，串口收到 `READY:DEXTEROUS_HAND_10CH_V2` 且 10 路舵机错峰平稳归中 `90°`。
- [ ] 依次发送 `OPEN`、`FIST`、`PINCH`、`POINT`、`OK`，确认无机械干涉、无舵机异响发烫。
- [ ] 发送 `STATUS` 返回 10 通道数值与当前姿态一致。
- [ ] 运行 `pytest tests/test_hand_controller.py` 全部通过（3/3）。
