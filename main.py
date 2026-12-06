#!/usr/bin/env python3
"""One Line, One Excuse.

Writes one funny sentence excusing another delay at a game studio, to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

The excuse: the final boss read the patch notes, unionized, and is now
demanding better working conditions — so launch waits until HR finishes
negotiating with him. It takes something real (crunch, labor disputes,
endless delay announcements) and pushes it one absurd step further: the
delay is not the developers' fault this time, it is the boss's. Written
exactly as the gate expects: plain UTF-8 text, one sentence, 160
characters, no trailing newline.
"""

import os

ENTRY = (
    "The final boss read the patch notes, unionized, and is now demanding "
    "better working conditions, so we're delaying launch until HR finishes "
    "negotiating with him."
)
OUTPUT_FILENAME = "entry.txt"
FALLBACK_DIR = "/output"


def output_dir() -> str:
    """Resolve the output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or FALLBACK_DIR


def main() -> None:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
