import sys
import xml.etree.ElementTree as ET
from pathlib import Path
import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "sdk"))
from hand_controller import (
    PRESET_GESTURES,
    build_all_channels_frame,
    build_gesture_frame,
    fingers_to_servo_channels,
    parse_firmware_gestures,
    parse_status_line,
)
from hand_gui import main as gui_main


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


def test_firmware_and_sdk_gestures_match():
    ino = REPO_ROOT / "控制代码" / "5.十舵机五指优化固件" / "dexterous_hand_v2" / "dexterous_hand_v2.ino"
    fw_gestures = parse_firmware_gestures(ino)
    assert fw_gestures == PRESET_GESTURES


def test_headless_gui_and_urdf():
    assert gui_main(["--headless-check"]) == 0
    urdf = ET.fromstring((REPO_ROOT / "urdf" / "dexterous_hand.urdf").read_text(encoding="utf-8"))
    joints = urdf.findall("joint")
    mimics = urdf.findall(".//mimic")
    assert len(joints) == 15
    assert len(mimics) == 5
