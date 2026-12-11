#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest 'Restart Required to Install Updates' popup
line to /output/entry.txt. Python 3 stdlib only, no network, deterministic.
"""

import os

LINE = (
    "Restart required now: 40 unsaved tabs, the render stuck at 97%, "
    "and the client already on the call for your demo in 4 minutes \u2014 "
    # The em dash above is U+2014, one character; the sealed gate counts
    # characters, not bytes, so the line is 177 chars / 179 bytes UTF-8.
    "this update waited 3 weeks for this exact moment."
)


def main() -> None:
    line = LINE
    # Gate: the sealed scorer accepts UTF-8 text of 1 to 199 characters,
    # not only white space. Refuse to write anything that would fail it.
    assert isinstance(line, str)
    assert 1 <= len(line) <= 199, f"line is {len(line)} chars, must be 1-199"
    assert line.strip(), "line must not be only white space"
    line.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()
