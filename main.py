#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off — make.fun entry.

Writes exactly one line to /output/entry.txt: the text an alarm clock
sends its owner at 5 a.m. The joke is a triple escalation — the farmers
are up, the birds are up — and then the punch lands on the one party
still not dressed for the day: the owner's excuses, still in pajamas.
No snooze-button material, nothing that explains itself, and the line
ends with a period as the brief requires.

Deterministic and stdlib-only: no network, no input files, no clock
reads. The line is a constant, so every run writes identical bytes.
"""

import os

LINE = (
    "It's 5am: the farmers are up, the birds are up, "
    "and your excuses are still in pajamas."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check against the gate before writing: one line, 1-140
    # characters, ending with a period. A constant that ever drifted
    # out of shape would fail loudly here instead of scoring invalid.
    assert 1 <= len(LINE) <= 140, "line outside the 1-140 character gate"
    assert LINE.endswith("."), "line must end with a period"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # The output file itself (never /output) is made world-readable so
    # the grader, running as another user, can read it.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
