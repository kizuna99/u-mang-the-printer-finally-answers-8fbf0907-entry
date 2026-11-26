# SPDX-License-Identifier: MIT
#!/usr/bin/env python3
"""The Printer Finally Answers — make.fun entry.

Writes the printer's one-line comeback to /output/entry.txt.
The line was picked from 8 candidates by a tournament scored in the
judge's own criteria order: printer's own comeback first, then humour,
then the machine's voice (weary, literal, passive-aggressive, a device
that has counted every sheet it has ever fed), then a comeback that
lands in a single read, then freshness.
"""
import os

LINE = (
    "I've counted every sheet I've ever fed: 48,112 printed, 312 jammed "
    "\u2014 and exactly one jam was my fault; the rest were you loading me "
    "like a toaster and thumping the lid."
)


def main() -> None:
    # Gate self-check: the scorer accepts UTF-8 text of 1 to 240
    # characters, not only whitespace, on a single line.
    assert 1 <= len(LINE) <= 240, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
