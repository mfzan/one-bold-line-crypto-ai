#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt. Deterministic: the line is a fixed literal, so
every run produces byte-identical output.
"""

import os

# The prediction, exactly as submitted: an AI agent clearing a crypto
# exchange's KYC check on on-chain reputation alone, with no human ID
# behind it. Written with no trailing newline, so the file holds
# exactly 124 characters.
LINE = (
    "In 2027, an AI agent will pass a crypto exchange's KYC check "
    "using only its on-chain reputation, with no human ID behind it."
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-200 characters of
    # non-whitespace text, so fail loudly here instead of shipping an
    # invalid entry.
    assert 1 <= len(LINE) <= 200, f"entry line is {len(LINE)} chars"
    assert LINE == LINE.strip(), "entry line must not have edge whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
