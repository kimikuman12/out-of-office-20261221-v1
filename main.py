#!/usr/bin/env python3
"""Write a one-line out-of-office auto-reply to /output/entry.txt."""

import os

LINE = (
    "I am away until Jan 5, recharging somewhere with no signal and one "
    "suspiciously judgmental goat; urgent matters go to Future Me, who has "
    "already filed a complaint."
)


def _write_to(directory):
    """Write LINE (plus trailing newline) into directory/entry.txt."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return target


def write_entry():
    # Primary destination required by the bounty; the local fallback keeps
    # the program from ever crashing on a read-only repo / missing /output.
    try:
        return _write_to("/output")
    except OSError:
        return _write_to("./out")


if __name__ == "__main__":
    path = write_entry()
    print(f"wrote {len(LINE)} chars to {path}")
