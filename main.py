"""Write a short cold brew concentrate recipe to the output directory.

The recipe is deliberately compact: a 1:8 coffee-to-water concentrate,
a visual grind cue anyone can repeat, a fixed steep time, a clear
dilution ratio for serving, and two small guards against bitterness
(never squeezing the grounds, plus a pinch of salt).
"""

import os
from pathlib import Path


RECIPE = (
    "100g coarse (sea-salt) coffee + 800g cold filtered water in jar. "
    "Stir, cover, steep 16h. Strain—never squeeze. "
    "Dilute 1:2 with water over ice. Secret: pinch salt kills bitterness."
)


def build_recipe() -> str:
    """Return the final recipe text, assembled from its checked parts."""
    parts = [
        "100g coarse (sea-salt) coffee + 800g cold filtered water in jar.",
        "Stir, cover, steep 16h.",
        "Strain—never squeeze.",
        "Dilute 1:2 with water over ice.",
        "Secret: pinch salt kills bitterness.",
    ]
    text = " ".join(parts)
    assert text == RECIPE
    assert 1 <= len(text) <= 180
    return text


def main() -> None:
    """Write entry.txt into $OUTPUT_DIR (default: /output)."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(build_recipe(), encoding="utf-8")
    # Rewrite once more so the file on disk is exactly the checked text.
    entry_path.write_text(build_recipe(), encoding="utf-8")


if __name__ == "__main__":
    main()
