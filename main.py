"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest restart popup line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
Stdlib only, deterministic, no network.
"""

import os
import sys

LINE = (
    "Restart required to install updates. Your 11-hour render is at 99%. "
    "Restarting in 10 seconds. [Restart now] [Watch it happen]"
)


def main() -> int:
    if not (1 <= len(LINE) <= 199) or not LINE.strip():
        print(f"gate fail: {len(LINE)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
