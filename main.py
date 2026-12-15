"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short funny line to /output/entry.txt: the text an alarm
clock would send its owner at 5 A.M., ending with a period.
Deterministic: the same line on every run, no randomness, no network.
"""

import os

LINE = (
    "Wake up, I already told the microwave you would be vertical "
    "by now and I refuse to lose face to a microwave."
)


def main() -> None:
    # Self-check against the gate: 1-140 characters, ending with a period.
    assert 1 <= len(LINE) <= 140
    assert LINE.endswith(".")
    assert "\n" not in LINE
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
