"""Cross-Platform 10-Servo & 5-Finger GUI for Multi-Finger Dexterous Manipulator.

Usage:
  python sdk/hand_gui.py                 # Launch interactive Tkinter control panel
  python sdk/hand_gui.py --port COM5     # Pre-fill serial port
  python sdk/hand_gui.py --headless-check # Validate controller state & frames without X11 display
"""

from __future__ import annotations

import argparse
import sys
from typing import List, Optional

from hand_controller import (
    FINGER_NAMES,
    PRESET_GESTURES,
    SAFE_MAX_DEG,
    SAFE_MIN_DEG,
    build_all_channels_frame,
    build_gesture_frame,
    fingers_to_servo_channels,
)


class HandGuiState:
    """Testable UI model backing both headless verification and the Tkinter window."""

    def __init__(self) -> None:
        self.finger_flex: List[float] = [90.0] * 5
        self.channels: List[int] = fingers_to_servo_channels(self.finger_flex)
        self.last_tx_frame: str = build_all_channels_frame(self.channels)

    def set_finger(self, finger_idx: int, flex_deg: float) -> str:
        self.finger_flex[finger_idx] = max(SAFE_MIN_DEG, min(SAFE_MAX_DEG, float(flex_deg)))
        self.channels = fingers_to_servo_channels(self.finger_flex)
        self.last_tx_frame = build_all_channels_frame(self.channels)
        return self.last_tx_frame

    def set_channel(self, ch_idx: int, deg: float) -> str:
        self.channels[ch_idx] = int(round(max(SAFE_MIN_DEG, min(SAFE_MAX_DEG, float(deg)))))
        self.last_tx_frame = build_all_channels_frame(self.channels)
        return self.last_tx_frame

    def apply_gesture(self, name: str) -> str:
        tup = PRESET_GESTURES[name.upper()]
        self.finger_flex = list(tup)
        self.channels = fingers_to_servo_channels(self.finger_flex)
        self.last_tx_frame = build_gesture_frame(name)
        return self.last_tx_frame


def run_tk_gui(default_port: str = "COM3") -> None:
    import tkinter as tk
    from tkinter import ttk

    try:
        import serial  # type: ignore
    except ImportError:
        serial = None

    state = HandGuiState()
    ser_conn = {"port": None}

    root = tk.Tk()
    root.title("Multi-Finger Dexterous Manipulator — 10-Servo Control Panel (v1.3.0)")
    root.geometry("760x560")

    status_var = tk.StringVar(value=f"Dry-Run Ready | TX: {state.last_tx_frame.strip()}")
    port_var = tk.StringVar(value=default_port)

    def send_frame(frame: str) -> None:
        conn = ser_conn["port"]
        if conn is not None and getattr(conn, "is_open", False):
            conn.write(frame.encode("utf-8"))
            status_var.set(f"Sent -> {frame.strip()}")
        else:
            status_var.set(f"[Dry-Run] {frame.strip()}")

    top = ttk.Frame(root, padding=10)
    top.pack(fill="x")
    ttk.Label(top, text="Serial Port:").pack(side="left")
    ttk.Entry(top, textvariable=port_var, width=14).pack(side="left", padx=6)

    def toggle_serial() -> None:
        if serial is None:
            status_var.set("pyserial not installed — running in Dry-Run preview mode")
            return
        if ser_conn["port"] is not None:
            ser_conn["port"].close()
            ser_conn["port"] = None
            status_var.set("Disconnected")
            return
        try:
            ser_conn["port"] = serial.Serial(port_var.get().strip(), 115200, timeout=0.2)
            status_var.set(f"Connected to {port_var.get().strip()} @ 115200 bps")
        except Exception as exc:
            status_var.set(f"Connect failed: {exc}")

    ttk.Button(top, text="Connect / Disconnect", command=toggle_serial).pack(side="left", padx=4)

    g_frame = ttk.LabelFrame(root, text="Preset Gestures (预设手势)", padding=10)
    g_frame.pack(fill="x", padx=10, pady=6)

    ch_vars: List[tk.DoubleVar] = [tk.DoubleVar(value=90.0) for _ in range(10)]
    f_vars: List[tk.DoubleVar] = [tk.DoubleVar(value=90.0) for _ in range(5)]

    def sync_sliders() -> None:
        for i in range(5):
            f_vars[i].set(state.finger_flex[i])
        for i in range(10):
            ch_vars[i].set(state.channels[i])

    for g_name in ("OPEN", "FIST", "PINCH", "POINT", "OK", "HOME"):
        ttk.Button(
            g_frame,
            text=g_name,
            command=lambda n=g_name: (send_frame(state.apply_gesture(n)), sync_sliders()),
        ).pack(side="left", padx=6)

    panes = ttk.Frame(root, padding=10)
    panes.pack(fill="both", expand=True)

    left = ttk.LabelFrame(panes, text="5-Finger Differential Flexion (五指联动)", padding=10)
    left.pack(side="left", fill="both", expand=True, padx=(0, 6))
    for f_idx, f_name in enumerate(FINGER_NAMES):
        row = ttk.Frame(left)
        row.pack(fill="x", pady=6)
        ttk.Label(row, text=f"F{f_idx} {f_name}", width=12).pack(side="left")
        ttk.Scale(
            row,
            from_=SAFE_MIN_DEG,
            to=SAFE_MAX_DEG,
            variable=f_vars[f_idx],
            command=lambda val, idx=f_idx: (send_frame(state.set_finger(idx, float(val))), sync_sliders()),
        ).pack(side="left", fill="x", expand=True, padx=6)

    right = ttk.LabelFrame(panes, text="10 Individual PCA9685 Channels (CH0..CH9)", padding=10)
    right.pack(side="left", fill="both", expand=True, padx=(6, 0))
    for ch_idx in range(10):
        row = ttk.Frame(right)
        row.pack(fill="x", pady=2)
        ttk.Label(row, text=f"CH{ch_idx}", width=6).pack(side="left")
        ttk.Scale(
            row,
            from_=SAFE_MIN_DEG,
            to=SAFE_MAX_DEG,
            variable=ch_vars[ch_idx],
            command=lambda val, idx=ch_idx: send_frame(state.set_channel(idx, float(val))),
        ).pack(side="left", fill="x", expand=True, padx=4)

    ttk.Label(root, textvariable=status_var, relief="sunken", anchor="w", padding=6).pack(fill="x", side="bottom")
    root.mainloop()


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Dexterous Hand 10-Servo Control GUI")
    parser.add_argument("--port", default="COM3", help="Serial port name (e.g. COM3 or /dev/ttyACM0)")
    parser.add_argument("--headless-check", action="store_true", help="Verify GUI state machine headlessly")
    args = parser.parse_args(argv)
    if args.headless_check:
        st = HandGuiState()
        assert st.apply_gesture("PINCH").startswith("ALL:145,35,145,35,80,100")
        assert st.set_finger(1, 120.0).startswith("ALL:145,35,120,60,")
        print("HEADLESS_GUI_OK")
        return 0
    run_tk_gui(args.port)
    return 0


if __name__ == "__main__":
    sys.exit(main())
