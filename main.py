#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI in
2027 to /output/entry.txt. Pure standard library only; no network access.
"""

import os

# v2 (revised): one sharp claim instead of two clauses joined by "and".
# A dated, checkable milestone: the first billion-dollar company with no
# human employees, run by an AI agent and settled entirely on-chain.
LINE = (
    "By December 2027, an AI agent will run a billion-dollar company "
    "with zero human employees, paid, hired and governed entirely "
    "on-chain."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert text and not text.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
