"""Multi-Finger Dexterous Manipulator — 10-Servo Host Protocol & Gesture SDK."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Sequence, Tuple

NUM_SERVOS = 10
SAFE_MIN_DEG = 10.0
SAFE_MAX_DEG = 170.0

PRESET_GESTURES: Dict[str, Tuple[float, float, float, float, float]] = {
    "OPEN": (90.0, 90.0, 90.0, 90.0, 90.0),
    "HOME": (90.0, 90.0, 90.0, 90.0, 90.0),
    "FIST": (165.0, 165.0, 165.0, 165.0, 165.0),
    "PINCH": (145.0, 145.0, 80.0, 80.0, 80.0),
    "POINT": (150.0, 75.0, 165.0, 165.0, 165.0),
    "OK": (140.0, 140.0, 75.0, 75.0, 75.0),
}


def clamp_servo(angle_deg: float) -> float:
    return max(SAFE_MIN_DEG, min(SAFE_MAX_DEG, float(angle_deg)))


def fingers_to_servo_channels(finger_flex_deg: Sequence[float]) -> List[int]:
    """Map 5 finger flexion angles (deg) to 10 opposing PCA9685 servo channels."""
    if len(finger_flex_deg) != 5:
        raise ValueError("Expected 5 finger angles")
    channels: List[int] = []
    for deg in finger_flex_deg:
        a = clamp_servo(deg)
        b = clamp_servo(180.0 - a)
        channels.extend([int(round(a)), int(round(b))])
    return channels


def build_all_channels_frame(channel_angles: Sequence[float]) -> str:
    """Build v2 firmware batch command: ALL:<a0>,<a1>,...,<a9>\n."""
    if len(channel_angles) != NUM_SERVOS:
        raise ValueError(f"Expected {NUM_SERVOS} channel angles")
    vals = [str(int(round(clamp_servo(a)))) for a in channel_angles]
    return "ALL:" + ",".join(vals) + "\n"


def build_gesture_frame(gesture_name: str) -> str:
    key = gesture_name.strip().upper()
    if key not in PRESET_GESTURES:
        raise ValueError(f"Unknown gesture '{gesture_name}'. Available: {sorted(PRESET_GESTURES)}")
    return build_all_channels_frame(fingers_to_servo_channels(PRESET_GESTURES[key]))


def parse_status_line(line: str) -> List[int]:
    """Parse firmware telemetry line 'STATUS:90,90,...' into 10 integer angles."""
    s = line.strip()
    if not s.startswith("STATUS:"):
        raise ValueError(f"Invalid status line: {line!r}")
    parts = [int(tok.strip()) for tok in s[7:].split(",") if tok.strip()]
    if len(parts) != NUM_SERVOS:
        raise ValueError(f"Expected {NUM_SERVOS} status values, got {len(parts)}")
    return parts
