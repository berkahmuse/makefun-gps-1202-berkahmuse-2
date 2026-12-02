"""Where the GPS Finally Gives Up — one spoken line from the device.

The entry is a single line of navigation-device speech: the moment it
stops routing its driver and defects to a stranger who drives better.
The program writes that line, byte for byte, to /output/entry.txt.
"""

import os
from pathlib import Path

# The line itself. Flat device voice, a concrete little betrayal:
# it lists the white truck's virtues (indicating, merging, having a
# plan) as the indictment of the person holding it, then admits it
# has started rooting for him.
LINE = (
    "I give up \u2014 follow the white truck. He indicated, he merged, "
    "he has a plan; I've started rooting for him."
)

MAX_CHARS = 200


def check_gate(text: str) -> None:
    """Mirror the sealed gate: UTF-8 text, 1-200 chars, not blank."""
    if not text.strip():
        raise ValueError("entry is only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    text.encode("utf-8")  # raises if it cannot be UTF-8


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    directory = Path(override) if override else Path("/output")
    return directory / "entry.txt"


def main() -> None:
    check_gate(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
