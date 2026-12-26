import unittest

from animation.action_library import compile_action, supported_actions


class ActionLibraryTests(unittest.TestCase):
    def test_sample_action_compiles_to_absolute_timeline(self):
        result = compile_action("look_around_then_wave", 1.0, 5.0)
        self.assertEqual(result["keyframes"][0]["time_seconds"], 1.0)
        self.assertEqual(result["keyframes"][-1]["time_seconds"], 6.0)
        self.assertEqual(len(result["keyframes"]), 8)
        self.assertIn("right_arm_raise", result["keyframes"][4]["pose"])

    def test_action_frames_are_strictly_ordered(self):
        result = compile_action("wave", 2.0, 3.0)
        times = [frame["time_seconds"] for frame in result["keyframes"]]
        self.assertEqual(times, sorted(set(times)))

    def test_unknown_action_has_supported_list(self):
        with self.assertRaisesRegex(ValueError, "Supported actions"):
            compile_action("teleport", 0, 1)

    def test_invalid_duration_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "duration_seconds"):
            compile_action("idle", 0, 0)

    def test_supported_actions_are_sorted(self):
        actions = supported_actions()
        self.assertEqual(actions, sorted(actions))
        self.assertIn("look_around_then_wave", actions)


if __name__ == "__main__":
    unittest.main(verbosity=2)
