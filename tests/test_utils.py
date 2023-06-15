"""Basic sanity checks for NimbusScribe helpers."""

import unittest

from src.utils import load_templates, choose_mood


class UtilsSmokeTest(unittest.TestCase):
    def test_load_templates_has_neutral(self):
        catalog = load_templates()
        self.assertIn("neutral", catalog)

    def test_choose_mood_cycles_in_known_keys(self):
        mood = choose_mood()
        self.assertIn(mood, ["spark", "field", "neutral"])


if __name__ == "__main__":
    unittest.main()
