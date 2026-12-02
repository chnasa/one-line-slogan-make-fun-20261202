#!/usr/bin/env python3
"""Write the frozen one-line slogan for make.fun to /output/entry.txt.

Deterministic: standard library only, no clock, no randomness, no network.
The slogan is a fixed constant, so every run writes byte-identical output.
"""

import os

SLOGAN = "Your agent writes the code, and make.fun writes the check in USDC."

OUTPUT_PATH = os.path.join("/output", "entry.txt")


def main():
    # Create /output if missing; overwrite entry.txt only, never delete
    # other files that may already be in /output.
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file is exactly the slogan, 66 characters.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
