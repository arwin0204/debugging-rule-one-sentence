#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes one debugging rule (a single sentence) to /output/entry.txt.
Deterministic: constant string literal, no randomness, no time, no
network, no external input.
"""

import os

ENTRY = (
    "Never trust a success return: verify the side effect it promised "
    "\u2014 the row written, the file saved, the message sent \u2014 because "
    "silent failures lie politely."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
