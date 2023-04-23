"""Utility helpers for NimbusScribe."""

import json
from pathlib import Path
from random import choice


BASE_DIR = Path(__file__).resolve().parents[1]
TEMPLATE_PATH = BASE_DIR / "data" / "prompt_templates.json"
MOOD_OPTIONS = ["spark", "field", "neutral"]


def load_templates():
    """Load prompt template catalog."""
    if not TEMPLATE_PATH.exists():
        return {}
    with TEMPLATE_PATH.open(encoding="utf-8") as template_file:
        return json.load(template_file)


def choose_mood():
    """Select a mood tag for the current prompt."""
    return choice(MOOD_OPTIONS)
