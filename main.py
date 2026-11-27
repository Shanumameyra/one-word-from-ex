#!/usr/bin/env python3
"""One Word From Your Ex — make.fun entry.

Writes exactly one word to the harness output path (/output/entry.txt).

The word: Refund.
  The word my ex would use to describe me. I was a purchase she
  returned: defective on arrival, not as advertised, and she wants
  her money back. One word, no punctuation, instantly readable as
  a verdict on a former partner — funny because it stings, and it
  stings because it is true.
"""

import os
import sys

WORD = "Refund"


def harness_output_path():
    """Resolve the harness output file path.

    The grader runs `python3 -P -s /bot/main.py` with no arguments and
    sets MAKEFUN_OUTPUT_DIR to the output directory (/output in the
    container, a host directory on the process driver). Honour, in
    order: an argv[1] file path, a MAKEFUN_OUTPUT / OUTPUT_PATH file
    path, MAKEFUN_OUTPUT_DIR as a directory, then /output/entry.txt.
    """
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    for var in ("MAKEFUN_OUTPUT", "OUTPUT_PATH", "OUTPUT_FILE"):
        value = os.environ.get(var)
        if value:
            return value
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    text = WORD
    # Gate: 1-24 UTF-8 characters, not only whitespace, exactly one word.
    assert 1 <= len(text) <= 24, "entry out of length bounds"
    assert text.strip() == text and len(text.split()) == 1, "entry must be one word"
    assert len(text.encode("utf-8")) == 6, "entry must be exactly 6 bytes"
    path = harness_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Harness output FIRST: the grader mounts the repo read-only, so this
    # write must succeed before any local copy is attempted.
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Local copy for the repo, best effort only (read-only mount safe).
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        if os.path.abspath(local) != os.path.abspath(path):
            with open(local, "w", encoding="utf-8") as f:
                f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()
