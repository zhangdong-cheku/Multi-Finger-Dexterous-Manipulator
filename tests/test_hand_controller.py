import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sdk"))
from hand_controller import (
    build_all_channels_frame,
    build_gesture_frame,
    fingers_to_servo_channels,
    parse_status_line,
)


def test_finger_differential_mapping():
    chs = fingers_to_servo_channels([90, 150, 120, 100, 170])
    assert chs == [90, 90, 150, 30, 120, 60, 100, 80, 170, 10]


def test_gesture_frame_and_clamping():
    frame = build_gesture_frame("FIST")
    assert frame.startswith("ALL:165,15,")
    clamped = build_all_channels_frame([-10, 200] + [90] * 8)
    assert clamped.startswith("ALL:10,170,90,")


def test_parse_status_line():
    vals = parse_status_line("STATUS:90,90,145,35,80,100,80,100,80,100\n")
    assert len(vals) == 10 and vals[2] == 145
    with pytest.raises(ValueError):
        parse_status_line("ERR:BAD")
