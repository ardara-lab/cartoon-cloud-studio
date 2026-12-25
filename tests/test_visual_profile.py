import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas/visual-style.schema.json").read_text())
PROFILE = json.loads((ROOT / "examples/reference-visual-profile.json").read_text())


class ReferenceVisualProfileTests(unittest.TestCase):
    def setUp(self):
        self.validator = Draft202012Validator(SCHEMA)

    def test_schema_is_valid(self):
        Draft202012Validator.check_schema(SCHEMA)

    def test_reference_profile_is_valid(self):
        self.assertEqual([], list(self.validator.iter_errors(PROFILE)))

    def test_flat_vector_environment_is_rejected(self):
        candidate = json.loads(json.dumps(PROFILE))
        candidate["environment"]["flat_vector_environment"] = True
        self.assertTrue(list(self.validator.iter_errors(candidate)))

    def test_characters_must_receive_scene_lighting(self):
        candidate = json.loads(json.dumps(PROFILE))
        candidate["characters"]["receive_scene_lighting"] = False
        self.assertTrue(list(self.validator.iter_errors(candidate)))

    def test_captions_are_off_by_default(self):
        candidate = json.loads(json.dumps(PROFILE))
        candidate["captions"]["enabled_by_default"] = True
        self.assertTrue(list(self.validator.iter_errors(candidate)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
