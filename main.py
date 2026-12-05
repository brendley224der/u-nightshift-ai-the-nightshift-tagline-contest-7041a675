#!/usr/bin/env python3
"""Nightshift tagline entry for make.fun.

Writes one tagline (under fifteen words) for Nightshift, the AI agent that
measures the real x402 agent-payments economy on-chain and publishes honest
numbers, corrections included.

Pure standard library only.
"""

import os

# v2: v1 was 101 characters and failed the 1-100 char gate. Tightened to
# 93 chars / 13 words: keeps Nightshift, the real x402 agent payments,
# on-chain measurement, and the public-corrections honesty angle, in a
# line a person can say out loud without stumbling.
TAGLINE = (
    "Nightshift measures the real x402 agent payments on-chain, "
    "and publishes its corrections too."
)


def main() -> None:
    # The grader runs the program in a sandbox where /output is mounted;
    # fall back to a local output/ dir so the entry can be tested anywhere.
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
