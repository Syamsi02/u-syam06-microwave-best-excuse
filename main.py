#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

Writes one line (the microwave's excuse for cold food after a full spin)
to /output/entry.txt. Pure standard library, deterministic: the same
text on every run.
"""

import os

ENTRY = "I spun it for three full minutes \u2014 if it's still cold, the magnetron called in sick, not me."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
    if not (1 <= len(ENTRY) <= 280) or not ENTRY.strip():
        raise ValueError("entry fails the 1-280 character gate")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
