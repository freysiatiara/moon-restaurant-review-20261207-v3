#!/usr/bin/env python3
"""One-sentence Moon restaurant review (v3 evolution of the Best Version).

Writes the winning review sentence to /output/entry.txt (stdlib only).
Deterministic: the same sentence, byte for byte, on every run.
"""

import os

ENTRY = (
    "As a retired Michelin inspector, I rate the Moon's only restaurant "
    "two stars: the cheese course is literally the floor, the wine list "
    "is one bottle of recycled water, and the $12,000 bill still felt "
    "cheap for an Earthrise like that."
)


def main():
    # Validation guard: ENTRY must be exactly one sentence of 1-240 chars
    # (exactly one trailing period, no internal sentence-ending period).
    if not (1 <= len(ENTRY) <= 240):
        raise ValueError(f"ENTRY length {len(ENTRY)} outside 1..240")
    if not ENTRY.endswith(".") or ENTRY.count(".") != 1:
        raise ValueError("ENTRY must be a single sentence ending with one period")
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
