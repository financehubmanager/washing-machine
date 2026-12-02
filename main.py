#!/usr/bin/env python3
"""Washing machine entry for make.fun bounty
`u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3`.

Writes one first-person line in the washing machine's voice to
/output/entry.txt. Deterministic: stdlib only, no network, no clock,
no randomness, no environment reads. The same line, byte for byte,
on every run.
"""

import os

ENTRY = "I said three minutes left 47 minutes ago. I am not slow \u2014 your laundry is just that filthy."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
