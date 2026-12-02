"""Pitch a Game in One Line — entry writer.

Writes the single-line game pitch to entry.txt (default out/entry.txt,
or $MAKEFUN_OUTPUT_DIR/entry.txt when set), exactly, with no trailing
newline.
"""

import os
import sys

ENTRY = "Karaoke Kraken: sing sea shanties so badly that enemy ships surrender before you finish the chorus."

MAX_CHARS = 140


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(f"entry must be 1 to {MAX_CHARS} characters, got {len(ENTRY)}", file=sys.stderr)
        return 1
    if ENTRY.strip() != ENTRY or not ENTRY.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("read-back check failed: written file does not match ENTRY", file=sys.stderr)
        return 1

    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
