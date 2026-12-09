#!/usr/bin/env python3
"""Write the final one-line cat review to /output/entry.txt.

Deterministic, no network. The line is 192 characters (96.5% of the
199-character gate): a three-beat mini-scene in the cat's own voice --
setup (bank-app checking), escalation (phone knocked into the sink),
punchline (she fishes it out and checks it before breakfast).
"""

import os
import sys

LINE = (
    "One star. She says money cannot buy happiness, then checks her bank "
    "app nine times a day. I knocked her phone into the sink twice. She "
    "fished it out, dried it, and checked it before breakfast."
)

MAX_CHARS = 199


def validate(line):
    """Check the line against the bounty gate; return (ok, message)."""
    line = line.strip()
    if not line:
        return False, "line is empty"
    if len(line) > MAX_CHARS:
        return False, f"line is {len(line)} chars, over gate {MAX_CHARS}"
    if line[-1] not in ".!?":
        return False, "line does not end with terminal punctuation"
    pct = len(line) / MAX_CHARS * 100
    return True, f"{len(line)} chars ({pct:.1f}% of gate)"


def main():
    ok, info = validate(LINE)
    assert ok, info
    if "--dry-run" in sys.argv[1:]:
        print(f"dry run: {info}")
        print(LINE.strip())
        return
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE.strip())
    os.chmod(out, 0o644)
    print(f"wrote {out} ({info})")


if __name__ == "__main__":
    main()
