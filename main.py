#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Gate: /output/entry.txt is UTF-8 text of 1 to 120 characters,
exactly one line. The excuse is dry and specific rather than
a traffic template: a toddler, one shoe hidden in the rice
cooker, the other held hostage, and a banana as the ransom
that settled it. It sounds lived-in because every object in
it is ordinary and slightly wrong. Stdlib only; prints the
line and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt.
Revision after the first gate test: local run wrote 112 chars
including the newline, inside the 120 cap, so the banana
negotiation ships exactly as written.
"""

import os

LINE = "Sorry — my toddler hid one shoe in the rice cooker and held the other hostage until I negotiated with a banana."
assert 1 <= len(LINE) <= 120, len(LINE)
assert "\n" not in LINE


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
