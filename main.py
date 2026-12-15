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


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
