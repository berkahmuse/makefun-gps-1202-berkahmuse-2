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
    """Mirror the sealed gate, plus this bounty's one-line shape.

    The gate wants UTF-8 text of 1-200 chars, not only white space.
    The task wants a single spoken line, so also refuse any line
    break or padding whitespace that would change how it reads.
    """
    if not text.strip():
        raise ValueError("entry is only white space")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one line with no padding whitespace")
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
    # Write beside the target, then rename over it: the grader only
    # ever sees the complete line, never a half-written entry.txt,
    # and a rerun replaces the previous run's bytes exactly.
    staging = target.with_name(target.name + ".tmp")
    staging.write_bytes(LINE.encode("utf-8"))
    os.replace(staging, target)


if __name__ == "__main__":
    main()
