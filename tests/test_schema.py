import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas/cartoon-project.schema.json").read_text())
VALID = json.loads((ROOT / "examples/sample-project.json").read_text())
INVALID = json.loads((ROOT / "examples/invalid-project.json").read_text())


class ProjectSchemaTests(unittest.TestCase):
    def setUp(self):
        self.validator = Draft202012Validator(SCHEMA, format_checker=FormatChecker())

    def test_schema_is_valid(self):
        Draft202012Validator.check_schema(SCHEMA)

    def test_sample_project_is_valid(self):
        errors = sorted(self.validator.iter_errors(VALID), key=lambda e: list(map(str, e.path)))
        self.assertEqual([], [f"{list(e.path)}: {e.message}" for e in errors])

    def test_invalid_fixture_is_rejected(self):
        self.assertGreater(len(list(self.validator.iter_errors(INVALID))), 0)

    def test_unknown_root_field_is_rejected(self):
        candidate = json.loads(json.dumps(VALID))
        candidate["unexpected"] = True
        self.assertTrue(list(self.validator.iter_errors(candidate)))

    def test_wrong_units_are_rejected(self):
        candidate = json.loads(json.dumps(VALID))
        candidate["project"]["units"] = "feet"
        self.assertTrue(list(self.validator.iter_errors(candidate)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
