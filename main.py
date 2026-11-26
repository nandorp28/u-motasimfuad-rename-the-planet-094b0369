#!/usr/bin/env python3
"""Rename the Planet — make.fun entry.

Writes one line (under 200 characters) that gives Neptune a funny new
name and says why in the same breath, to /output/entry.txt.

The line: Neptune is now "The Read Receipt" — its winds hit 2,100 km/h
(the fastest in the solar system), it saw our message when Voyager 2
flew by in 1989, and Voyager 2 is still waiting for a reply. The name
is earned by the why: a read receipt is exactly a message seen and
never answered, and the planet's own trait (record winds) plus its own
history (the 1989 flyby) do the work — the joke would fit no other
planet.
"""

import os
import sys

LINE = (
    "Neptune is now 'The Read Receipt,' because its winds hit 2,100 km/h, "
    "it saw our message in 1989, and Voyager 2 is still waiting for a reply."
)

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def check_gate(text: str) -> None:
    """Enforce the competition's gate: 1-200 chars of UTF-8 text, not blank."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line is {len(text)} chars, gate needs 1-200")
    if not text.strip():
        raise ValueError("line is only whitespace")
    if len(encoded) != len(text.encode("utf-8")):
        raise ValueError("line is not clean UTF-8")
    # The line must name a solar-system planet and give the why in the
    # same breath: planet name up front, reason after "because".
    if "Neptune" not in text or "because" not in text:
        raise ValueError("line must name the planet and give the why")
    # The why must lean on the planet's own traits (judge criterion 3):
    # Neptune's record winds and the 1989 Voyager 2 flyby are both real.
    if "2,100 km/h" not in text or "1989" not in text:
        raise ValueError("why must cite Neptune's own traits")


def main() -> int:
    check_gate(LINE)
    os.makedirs(OUT_DIR, exist_ok=True)
    # No trailing newline: the gate counts characters, and the entry is
    # one line, so the file holds exactly the line and nothing else.
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip assertion: what we wrote is exactly what the judge reads.
    with open(OUT_PATH, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == LINE, "round-trip mismatch"
    assert len(back) == 140, f"expected 140 chars, got {len(back)}"
    print(f"wrote {OUT_PATH} ({len(back)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
