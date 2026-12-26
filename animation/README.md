# Renderer-neutral character action library

This package translates a semantic action name into normalized character pose
keyframes. It is deliberately independent of Blender, Three.js, and any
particular rig naming convention.

## Example

```python
from animation.action_library import compile_action

timeline = compile_action(
    "look_around_then_wave",
    start_seconds=1.0,
    duration_seconds=5.0,
)
```

The result contains absolute `time_seconds` values and semantic pose channels
such as `head_yaw`, `right_arm_raise`, and `right_arm_wave`. Angles are in
degrees; `body_bob` is a normalized vertical offset. A renderer adapter must
map these channels to its own character rig and convert units as required.

## Current scope

- Includes `idle`, `look_left`, `look_right`, `wave`, and
  `look_around_then_wave`.
- Expands normalized action timing into absolute project seconds.
- Rejects unknown action names and invalid time ranges.
- Does not yet drive the Blender benchmark or provide a production-quality
  humanoid rig, foot planting, motion blending, or inverse kinematics.
