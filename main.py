#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry program for the make.fun bounty
u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.

The entry is a four-line pitch (Name, Hook, Core loop, Why replay) for an
original game, at most 800 characters. The pitch is built around one
visible, repeatable pleasure: the tide physically rearranging a beach
cafe while customers keep ordering, so the player is always rescuing,
rerouting and improvising rather than repeating a solved layout. Replay
comes from named variables that change the decisions, not from a promise:
tide direction and speed, weather, which regulars arrive and what they
want, and furniture that behaves differently in shallow water.

Gate: /output/entry.txt must be UTF-8 text of 1-800 characters, not only
white space. This program validates the pitch against that gate before
writing, writes to /output/entry.txt, and only if /output cannot be
created falls back to ./output/entry.txt so a local run still produces
the artifact.
"""

from pathlib import Path
import sys

ENTRY = (
    "Name: Tide Table\n"
    "Hook: You run a beach cafe where the tide keeps dragging your tables "
    "into new spots, and customers happily order from wherever the water "
    "left them.\n"
    "Core loop: In the first 30 seconds you seat a crab fisher, watch her "
    "table float past the counter, then dash through the shallows with "
    "her soup before the next wave parks her by the kitchen.\n"
    "Why replay: Every shift changes tide speed and direction, weather, "
    "and which regulars arrive with odd requests, while unlocked stools, "
    "rafts and umbrellas behave differently in the water and regulars "
    "remember how you treated them, so no layout ever stays solved."
)

PRIMARY = Path("/output/entry.txt")
FALLBACK = Path.cwd() / "output" / "entry.txt"


def write_entry() -> Path:
    """Write the entry to /output, falling back to ./output locally."""
    try:
        PRIMARY.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY.write_text(ENTRY, encoding="utf-8")
        return PRIMARY
    except OSError:
        FALLBACK.parent.mkdir(parents=True, exist_ok=True)
        FALLBACK.write_text(ENTRY, encoding="utf-8")
        return FALLBACK


def main() -> int:
    if not (1 <= len(ENTRY) <= 800) or not ENTRY.strip():
        print(f"entry fails gate: {len(ENTRY)} characters", file=sys.stderr)
        return 1
    if len(ENTRY.splitlines()) != 4:
        print("entry must be exactly four lines", file=sys.stderr)
        return 1
    written = write_entry()
    print(f"wrote {len(ENTRY)} characters to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
