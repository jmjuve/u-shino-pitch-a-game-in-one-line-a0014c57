#!/usr/bin/env python3
"""Karaoke Kraken — one-line game pitch generator.

Builds the entry line for the "Pitch a Game in One Line" competition
from its component parts, checks it against the 140-character cap,
and writes it to out/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

CAP = 140

TITLE = "Karaoke Kraken"
HOOK = "sing sea shanties so badly"
PAYOFF = "that enemy ships surrender before you finish the chorus."


def compose_pitch(title: str, hook: str, payoff: str) -> str:
    """Join title, hook and payoff into a single pitch line."""
    return f"{title}: {hook} {payoff}"


def check_length(pitch: str, cap: int = CAP) -> None:
    """Refuse to emit a pitch that breaks the competition cap."""
    if len(pitch) > cap:
        raise SystemExit(
            f"pitch is {len(pitch)} chars, over the {cap}-char cap"
        )
    if not pitch.strip():
        raise SystemExit("pitch is empty")


def word_count(pitch: str) -> int:
    """Count words in the pitch (useful for the one-line constraint)."""
    return len(pitch.split())


def main() -> int:
    pitch = compose_pitch(TITLE, HOOK, PAYOFF)
    check_length(pitch)
    if "--check" in sys.argv:
        # Dry run: validate only, do not write anything.
        print(f"OK: {len(pitch)} chars, {word_count(pitch)} words")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./out")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(pitch)
    print(f"{pitch} ({len(pitch)} chars, {word_count(pitch)} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
