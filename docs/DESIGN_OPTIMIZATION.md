# 设计优化与代码升级报告 / Design & Code Optimization Guide

> 适用项目：**多指灵巧操作手 (`Multi-Finger-Dexterous-Manipulator`)** · 开源协议：`MIT` · 参数化 CAD 兼容 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)**

---

## 一、参数化 CAD 设计优化（AISCAD / OpenSCAD 原生兼容）

- **新增参数化模型**：[`../cad_parametric/mg90s_calibration_jig.scad`](../cad_parametric/mg90s_calibration_jig.scad)
- **解决的工程痛点**：5 槽 MG90S 舵机批量 90° 归中校准治具（装配摇臂前防止偏心堵转扫齿）
- **English Summary**: 5-bay MG90S 90-degree centering fixture for zero-calibration before horn installation

> [!TIP]
> 直接在 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 中打开 `.scad` 文件，即可实时拖动右侧参数滑块调节公差与尺寸、执行多零件 `.scadz` 拆解与体素 FEM 校核，并一键导出 `.STL` / `.STEP` / `.3MF` 用于 3D 打印。

---

## 二、机械结构、3D 打印 DFM 与电控设计优化（中文）

1. **上电零位校准治具**：新增 [`mg90s_calibration_jig.scad`](../cad_parametric/mg90s_calibration_jig.scad)，在安装球头拉杆前批量将 10 颗 MG90S 固定并上电归中 `90°`，避免装配误差造成舵机过流烧毁。
2. **指尖防滑与柔顺抓取**：建议在 `11.指尖外壳.STEP` 外侧包覆 1.5 mm 厚 95A TPU 防滑指套或硅胶垫，可将光滑圆柱体（水杯/试管）抓握摩擦系数提升 2 倍以上。
3. **拉杆长度微调与防松**：M2 螺纹拉杆旋入 M2 球头后建议滴加少量蓝色中强度螺纹胶（243），并保持左右成对拉杆长度误差 ≤ `0.5 mm`。
4. **供电去耦与防复位**：PCA9685 电源端并联 `1000 uF / 10V` 电解电容，杜绝五指同时握拳时压降引起 ESP32-S3 掉电重启。

### 推荐 3D 打印与加工工艺参数
- `PLA+ / PETG | 0.4 mm 喷嘴 | 层高 0.12~0.16 mm（指节精细件）| 3~4 层壁 | 40% 填充 | 直接导入 STEP 切片`

---

## 三、Mechanical, DFM & Electrical Optimizations (English)

1. **Zeroing Fixture**: Use [`mg90s_calibration_jig.scad`](../cad_parametric/mg90s_calibration_jig.scad) to center all 10 MG90S servos at `90°` before fastening pushrods.
2. **Fingertip Friction Upgrade**: Add 1.5 mm 95A TPU fingertip sleeves over `11.指尖外壳.STEP` to double grip friction on smooth cylinders.
3. **Linkage Symmetry**: Match paired M2 pushrod lengths within `±0.5 mm` and secure threads with medium-strength threadlocker.
4. **Power Decoupling**: Solder a `1000 uF / 10V` capacitor across the PCA9685 `V+` rail to prevent ESP32-S3 brownout during simultaneous FIST closure.

---

## 四、代码架构与安全优化摘要 / Code Optimization Summary

### 中文
- 新增全 10 舵机五指非阻塞优化主固件 [`控制代码/5.十舵机五指优化固件/dexterous_hand_v2/dexterous_hand_v2.ino`](../控制代码/5.十舵机五指优化固件/dexterous_hand_v2/dexterous_hand_v2.ino)：解决原版 `4.串口10舵机五指最终` 实际仅驱动 CH0/CH1 两路舵机的限制，完整驱动 PCA9685 全部 10 通道，采用 `100 Hz` 非阻塞插补、错峰上电归中（降低启动浪涌）、软限位保护（`10°~170°`）及 5 套预设手势（`OPEN`/`FIST`/`PINCH`/`POINT`/`OK`），并 100% 兼容旧版 `MODE1`/`MODE2`/`THUMB:`/`LR:`。
- 新增 Python 灵巧手协议与手势库 [`sdk/hand_controller.py`](../sdk/hand_controller.py) 与 3 项单元测试 [`tests/test_hand_controller.py`](../tests/test_hand_controller.py)。

### English
- Added full 10-channel non-blocking firmware [`控制代码/5.十舵机五指优化固件/dexterous_hand_v2/dexterous_hand_v2.ino`](../控制代码/5.十舵机五指优化固件/dexterous_hand_v2/dexterous_hand_v2.ino) upgrading the legacy 2-channel sketch to all 10 PCA9685 servos with 100 Hz non-blocking interpolation, staggered boot homing, `[10°, 170°]` soft limits, 5 preset gestures, and full backward compatibility.
- Added Python host SDK [`sdk/hand_controller.py`](../sdk/hand_controller.py) and 3 `pytest` unit tests.

### 本地自动化测试命令 / Verification Command
```bash
pytest -v tests/test_hand_controller.py
```
