#!/usr/bin/env python3
"""Entry for make.fun's "What You'd Do With Your Last $100" bounty.

Writes one line (<=280 chars) to /output/entry.txt: exactly what the
entrant would spend their last $100 on, and why.
"""

import os

ENTRY = (
    "$50 on a train ticket home to Yuncheng, $30 on a new coat for my dad, "
    "$20 on a scarf for my mum \u2014 because I spent years buying car parts "
    "for strangers, and my last $100 finally buys something for the two "
    "people who never asked for anything."
)


def main() -> None:
    # Guard the gate: one line, 1-280 characters, not only whitespace.
    line = ENTRY.strip()
    assert 1 <= len(line) <= 280, f"entry is {len(line)} chars"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
