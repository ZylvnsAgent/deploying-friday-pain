#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday — make.fun entry.

Writes the single entry line to /output/entry.txt.
Deterministic, no network, no arguments.
"""
import os

ENTRY = (
    'I deployed at 4:52 Friday, told my wife "five minutes", and spent our '
    "anniversary dinner watching Grafana from the restaurant bathroom."
)

OUTPUT_PATH = "/output/entry.txt"
GATE_MAX_CHARS = 140


def validate(entry):
    assert entry == entry.strip(), "entry must not have surrounding space"
    assert "\n" not in entry, "entry must be a single line"
    assert 0 < len(entry) <= GATE_MAX_CHARS, "entry must fit the 140-char gate"


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back so a silent write failure cannot pass unnoticed.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        assert fh.read().rstrip("\n") == ENTRY


if __name__ == "__main__":
    main()
