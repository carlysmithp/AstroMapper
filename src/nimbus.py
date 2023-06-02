"""Command-line helpers for NimbusScribe."""

import argparse
import random

from .utils import choose_mood, load_templates


def random_prompt(mood=None):
    """Pick one prompt from the catalog at random, optionally locked to a mood."""
    catalog = load_templates()
    chosen_mood = mood if mood in catalog else choose_mood()
    entry = random.choice(catalog.get(chosen_mood, catalog.get("neutral", [])))
    return f"[{chosen_mood}] {entry}"


def build_parser():
    """Build CLI parser for tone overrides."""
    parser = argparse.ArgumentParser(description="Sprint a NimbusScribe prompt.")
    parser.add_argument(
        "--mood",
        choices=["spark", "field", "neutral"],
        help="Request a specific mood bracket for the prompt.",
    )
    return parser


def main():
    """CLI entry."""
    parser = build_parser()
    args = parser.parse_args()
    prompt = random_prompt(mood=args.mood)
    print("\nPrompt of the moment:")
    print(prompt)
    print("\nTry saving notes alongside the label to track tone shifts.")


if __name__ == "__main__":
    main()
