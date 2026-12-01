#!/usr/bin/env python3
"""make.fun entry: "Last Words at 1 Percent".

Writes a single-line entry to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
The text is the phone's own last words as its battery dies at 1%.
Deterministic: every run produces byte-identical output.
"""

import os

# The entry, character for character. Do not rewrap or edit.
TEXT = (
    "At 1%, my last energy buys one final vibration: "
    "not a text, just to watch you check."
)


def build_output_dir() -> str:
    """Resolve the output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Hard gate: 1..200 characters, single line only.
    assert 1 <= len(TEXT) <= 200, f"entry out of range: {len(TEXT)} chars"
    assert "\n" not in TEXT, "entry must be a single line"

    output_dir = build_output_dir()
    os.makedirs(output_dir, exist_ok=True)

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)

    # Read back and verify byte-exact round trip.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    assert written == TEXT, "written file does not match entry text"

    print(f"wrote {path} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
