#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

One line, in the voice of the rice cooker itself: the appliance that has
sat on the counter for years, watched its person press the button and walk
away, and finally gets to say the thing it has held in.

The program writes exactly one line of text to ``entry.txt`` inside the
output directory. In the make.fun sandbox that directory is ``/output``;
locally it can be pointed elsewhere with ``MAKEFUN_OUTPUT_DIR`` so test
runs never touch the shared ``/output`` path.

The line is fixed and deterministic: two runs write byte-identical files.
It is checked here before it is written, against the same gate the
competition publishes -- UTF-8 text, 1 to 140 characters, not only
whitespace, a single line.

Usage:
    python3 main.py            write entry.txt
    python3 main.py --check    validate the line and print it, write nothing
"""

import os
import sys

# The line, built from its two halves: the setup (six years of watching
# one small, specific habit) and the punchline, saved for the last few
# words -- the thing the machine has been waiting to say.
SETUP = (
    "Six years you've pressed my button and walked away, "
    "then acted surprised when I beep"
)
PUNCHLINE = "as if the rice cooks itself."

MAX_CHARS = 140


def build_line():
    """Join setup and punchline into the single entry line."""
    return SETUP + " \u2014 " + PUNCHLINE


def validate(text):
    """Check the line against the competition's published gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return text


def output_path():
    """Where entry.txt goes: /output in the sandbox, overridable locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main(argv):
    text = validate(build_line())
    if "--check" in argv:
        print("%d characters: %s" % (len(text), text))
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
