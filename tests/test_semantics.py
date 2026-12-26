import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = json.loads((ROOT / "examples/sample-project.json").read_text())


def validate_references(project):
    errors = []
    asset_ids = {item["id"] for item in project["assets"]}
    for scene in project["scenes"]:
        if scene["environment"]["asset_id"] not in asset_ids:
            errors.append(f"scene {scene['id']}: unknown environment asset")
        object_ids = {obj["id"] for obj in scene["objects"]}
        for obj in scene["objects"]:
            if obj["asset_id"] not in asset_ids:
                errors.append(f"object {obj['id']}: unknown asset {obj['asset_id']}")
        for shot in scene["shots"]:
            for action in shot["actions"]:
                if action["object_id"] not in object_ids:
                    errors.append(f"shot {shot['id']}: unknown action object {action['object_id']}")
    return errors


def validate_keyframes(keyframes, start, end, label):
    errors = []
    previous = None
    for index, keyframe in enumerate(keyframes):
        timestamp = keyframe["time_seconds"]
        if timestamp < start - 1e-6 or timestamp > end + 1e-6:
            errors.append(f"{label}: keyframe {index} at {timestamp}s is outside [{start}, {end}]")
        if previous is not None and timestamp <= previous:
            errors.append(f"{label}: keyframe times must be strictly increasing")
        previous = timestamp
    return errors


def validate_timeline(project):
    errors = []
    total = project["project"]["duration_seconds"]
    scene_cursor = 0.0
    for scene in project["scenes"]:
        if scene["duration_seconds"] <= 0:
            errors.append(f"scene {scene['id']}: duration must be positive")
        if scene_cursor + scene["duration_seconds"] > total + 1e-6:
            errors.append(f"scene {scene['id']}: exceeds project duration")
        for shot in scene["shots"]:
            shot_start = shot["start_seconds"]
            shot_end = shot_start + shot["duration_seconds"]
            if shot_end > scene["duration_seconds"] + 1e-6:
                errors.append(f"shot {shot['id']}: exceeds scene duration")
            errors.extend(validate_keyframes(
                shot["camera"].get("keyframes", []), 0, shot["duration_seconds"],
                f"shot {shot['id']} camera"
            ))
            for action in shot["actions"]:
                action_start = action["start_seconds"]
                action_end = action_start + action["duration_seconds"]
                if action_end > shot["duration_seconds"] + 1e-6:
                    errors.append(f"action {action['action']}: exceeds shot duration")
                errors.extend(validate_keyframes(
                    action.get("keyframes", []), action_start, action_end,
                    f"action {action['action']}"
                ))
        scene_cursor += scene["duration_seconds"]
    for subtitle in project["subtitles"]:
        if subtitle["end_seconds"] <= subtitle["start_seconds"]:
            errors.append(f"subtitle {subtitle['id']}: end must follow start")
        if subtitle["end_seconds"] > total + 1e-6:
            errors.append(f"subtitle {subtitle['id']}: exceeds project duration")
    for track in project["audio"]:
        if track["start_seconds"] + track["duration_seconds"] > total + 1e-6:
            errors.append(f"audio {track['id']}: exceeds project duration")
    return errors


def validate_scale(project):
    errors = []
    reference = project["world"]["scale_reference"]
    character_height = reference["character_height_m"]
    door_height = reference["door_height_m"]
    if not 0.5 <= door_height / character_height <= 2.0:
        errors.append("scale reference: door-to-character height ratio is implausible")
    for scene in project["scenes"]:
        for obj in scene["objects"]:
            if obj["role"] == "character" and abs(obj["dimensions_m"][1] - character_height) > character_height * 0.25:
                errors.append(f"object {obj['id']}: character height differs from world scale reference by more than 25%")
    return errors


class SemanticValidationTests(unittest.TestCase):
    def test_sample_references_resolve(self):
        self.assertEqual([], validate_references(PROJECT))

    def test_sample_timeline_fits(self):
        self.assertEqual([], validate_timeline(PROJECT))

    def test_sample_scale_is_plausible(self):
        self.assertEqual([], validate_scale(PROJECT))

    def test_unknown_asset_is_reported(self):
        candidate = json.loads(json.dumps(PROJECT))
        candidate["scenes"][0]["objects"][0]["asset_id"] = "missing-asset"
        self.assertTrue(any("unknown asset" in e for e in validate_references(candidate)))

    def test_shot_outside_scene_is_reported(self):
        candidate = json.loads(json.dumps(PROJECT))
        candidate["scenes"][0]["shots"][0]["duration_seconds"] = 99
        self.assertTrue(any("exceeds scene duration" in e for e in validate_timeline(candidate)))

    def test_character_scale_mismatch_is_reported(self):
        candidate = json.loads(json.dumps(PROJECT))
        candidate["scenes"][0]["objects"][0]["dimensions_m"][1] = 3.4
        self.assertTrue(any("character height differs" in e for e in validate_scale(candidate)))

    def test_action_keyframe_outside_action_is_reported(self):
        candidate = json.loads(json.dumps(PROJECT))
        candidate["scenes"][0]["shots"][0]["actions"][0]["keyframes"][-1]["time_seconds"] = 7
        self.assertTrue(any("outside" in e and "action" in e for e in validate_timeline(candidate)))

    def test_camera_keyframe_order_is_enforced(self):
        candidate = json.loads(json.dumps(PROJECT))
        frames = candidate["scenes"][0]["shots"][0]["camera"]["keyframes"]
        frames[1]["time_seconds"] = frames[0]["time_seconds"]
        self.assertTrue(any("strictly increasing" in e for e in validate_timeline(candidate)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
