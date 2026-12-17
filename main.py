#!/usr/bin/env python3
"""One line for grandma about training AI.

The joke lands because the job is translated into the work grandma
already knows: raising a clever child who still mixes up cutlery.
Running this file leaves that single sentence in entry.txt inside
whichever output folder the runner points us at.
"""

import os
from pathlib import Path

# Kept as fragments so the sentence reads like a small scene:
# the job, the analogy, the daily chores, then grandma's own voice.
OPENING = "Grandma, I train AI like a bright grandchild:"
CHORES = "feed it homework, correct its manners,"
PUNCHLINE = "and say, 'No, dear, that's a spoon.'"

LINE = " ".join((OPENING, CHORES, PUNCHLINE))


def output_folder() -> Path:
    """Pick the runner's folder, preferring the make.fun variable."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def emit() -> Path:
    """Write the line (with a trailing newline) and return its path."""
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


def main() -> None:
    emit()


if __name__ == "__main__":
    main()
