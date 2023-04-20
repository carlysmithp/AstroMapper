"""Command-line helpers for NimbusScribe."""

import random
from pathlib import Path

from .utils import choose_mood, load_templates  # will create utils soon


def random_prompt():
    """Pick one prompt from the catalog at random."""
    catalog = load_templates()
    mood = choose_mood()
    entry = random.choice(catalog.get(mood, catalog.get("neutral", [])))
    return f"[{mood}] {entry}"


def main():
    """CLI entry."""
    prompt = random_prompt()
    print("\nPrompt of the moment:")
    print(prompt)
    print("\nTry saving notes alongside the label to track tone shifts.")


if __name__ == "__main__":
    main()
