"""Renderer-neutral character action library.

Action curves are normalized to [0, 1] so renderers can map channels to
their own rigs without embedding Blender object names in project data.
"""
from __future__ import annotations

from copy import deepcopy

# Each pose contains semantic channels in degrees. The renderer owns the rig map.
ACTIONS = {
    "idle": [
        {"at": 0.0, "pose": {"head_yaw": 0, "left_arm_swing": 0, "right_arm_swing": 0, "body_bob": 0}},
        {"at": 0.5, "pose": {"head_yaw": 0, "left_arm_swing": 3, "right_arm_swing": -3, "body_bob": 0.015}},
        {"at": 1.0, "pose": {"head_yaw": 0, "left_arm_swing": 0, "right_arm_swing": 0, "body_bob": 0}},
    ],
    "look_left": [
        {"at": 0.0, "pose": {"head_yaw": 0}},
        {"at": 0.35, "pose": {"head_yaw": -24}},
        {"at": 0.75, "pose": {"head_yaw": -24}},
        {"at": 1.0, "pose": {"head_yaw": 0}},
    ],
    "look_right": [
        {"at": 0.0, "pose": {"head_yaw": 0}},
        {"at": 0.35, "pose": {"head_yaw": 24}},
        {"at": 0.75, "pose": {"head_yaw": 24}},
        {"at": 1.0, "pose": {"head_yaw": 0}},
    ],
    "wave": [
        {"at": 0.0, "pose": {"right_arm_raise": 0, "right_arm_wave": 0}},
        {"at": 0.2, "pose": {"right_arm_raise": 58, "right_arm_wave": -18}},
        {"at": 0.4, "pose": {"right_arm_raise": 58, "right_arm_wave": 18}},
        {"at": 0.6, "pose": {"right_arm_raise": 58, "right_arm_wave": -18}},
        {"at": 0.8, "pose": {"right_arm_raise": 58, "right_arm_wave": 18}},
        {"at": 1.0, "pose": {"right_arm_raise": 0, "right_arm_wave": 0}},
    ],
    "look_around_then_wave": [
        {"at": 0.0, "pose": {"head_yaw": 0, "right_arm_raise": 0, "right_arm_wave": 0}},
        {"at": 0.18, "pose": {"head_yaw": -24, "right_arm_raise": 0, "right_arm_wave": 0}},
        {"at": 0.36, "pose": {"head_yaw": 24, "right_arm_raise": 0, "right_arm_wave": 0}},
        {"at": 0.5, "pose": {"head_yaw": 0, "right_arm_raise": 0, "right_arm_wave": 0}},
        {"at": 0.66, "pose": {"head_yaw": 0, "right_arm_raise": 58, "right_arm_wave": -18}},
        {"at": 0.78, "pose": {"head_yaw": 0, "right_arm_raise": 58, "right_arm_wave": 18}},
        {"at": 0.9, "pose": {"head_yaw": 0, "right_arm_raise": 58, "right_arm_wave": -18}},
        {"at": 1.0, "pose": {"head_yaw": 0, "right_arm_raise": 0, "right_arm_wave": 0}},
    ],
}


def compile_action(name: str, start_seconds: float, duration_seconds: float) -> dict:
    """Expand a named action into absolute-time semantic pose keyframes."""
    if name not in ACTIONS:
        supported = ", ".join(sorted(ACTIONS))
        raise ValueError(f"Unknown action '{name}'. Supported actions: {supported}")
    if start_seconds < 0:
        raise ValueError("start_seconds must be non-negative")
    if duration_seconds <= 0:
        raise ValueError("duration_seconds must be positive")

    frames = []
    for item in deepcopy(ACTIONS[name]):
        frames.append({
            "time_seconds": round(start_seconds + item["at"] * duration_seconds, 6),
            "pose": item["pose"],
        })
    return {
        "action": name,
        "start_seconds": start_seconds,
        "duration_seconds": duration_seconds,
        "keyframes": frames,
    }


def supported_actions() -> list[str]:
    """Return stable, sorted action identifiers."""
    return sorted(ACTIONS)
