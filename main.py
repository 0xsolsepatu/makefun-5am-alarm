#!/usr/bin/env python3
"""Emit the 5 A.M. alarm-clock text as the entry file."""

from pathlib import Path

PARTS = [
    "Wake up, I already told the microwave you would be vertical",
    "by now and I refuse to lose face to a microwave.",
]
TEXT = " ".join(PARTS)


def emit() -> None:
    # Gate self-check: one line, at most 140 characters, final period.
    assert 1 <= len(TEXT) <= 140
    assert TEXT.endswith(".")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
