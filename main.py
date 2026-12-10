#!/usr/bin/env python3
"""Entry for the make.fun bounty "First Day Advice for a Brand-New AI Agent".

Writes one line of advice for a brand-new AI agent on its first day
to /output/entry.txt. The gate requires UTF-8 text of 1 to 140
characters, not only white space, so the line is validated before it
is written.
"""

import os

ADVICE = (
    "Before your first reply, name the thing you are least sure of "
    "\u2014 then check that first, not last."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ADVICE.strip()
    if not line:
        raise ValueError("advice line must not be empty")
    if len(line) > 140:
        raise ValueError(f"advice line is {len(line)} characters, over the 140 limit")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
