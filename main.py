#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes one line of advice for someone starting over to entry.txt in
the output directory. Standard library only; no network.
"""

import os
import sys

LINE = (
    "Keep one small promise to yourself today; that's how you learn "
    "your own word can be trusted again."
)

MAX_CHARS = 120


def main() -> int:
    line = LINE
    if line != line.strip() or not line:
        print("error: line is empty or padded", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be one line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: line is {len(line)} characters", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
