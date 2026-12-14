#!/usr/bin/env python3
"""Taste of home: buttermilk biscuits, one frozen trick.

A named dish plus the single trick that makes it taste like
home, mouth-watering first. Standard library only, no network.
Revised after gate check: dish and trick both named.
"""

import os
from pathlib import Path

LINE = (
    "Golden, flaky buttermilk biscuits - grate frozen butter "
    "straight into the flour so every bite shatters into steam, "
    "like Grandma's kitchen at 7 a.m."
)
MAX_CHARS = 240
ANCHORS = ("biscuits", "frozen butter", "steam")


def validate(line):
    """Gate: single trimmed line, cap held, dish and trick named."""
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must be a single trimmed line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars over the {MAX_CHARS} gate")
    lowered = line.lower()
    missing = [word for word in ANCHORS if word not in lowered]
    if missing:
        raise ValueError(f"anchors missing: {missing}")
    if "grate" not in lowered:
        raise ValueError("the one trick lost its verb")
    # Frozen butter grated, never melted: melted butter makes
    # cake, grated frozen butter makes shattering layers.
    assert "frozen" in lowered and "flour" in lowered
    assert "grandma" in lowered, "home needs a person in it"
    assert line.startswith("Golden"), "mouth-watering first"
    return line


def main():
    line = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"biscuits out, {len(line)} chars, steam rising")


if __name__ == "__main__":
    main()
