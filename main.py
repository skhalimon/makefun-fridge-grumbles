#!/usr/bin/env python3
# Fridge grumbles entry: emit the 2 AM complaint for the harness.
import os as _os
import sys as _sys
from pathlib import Path as _P

LINE = (
    "It's 2 AM. Close me or commit: that leftover cake has seen you "
    "three times tonight and it's starting to feel led on."
)
MAX_CHARS = 139  # brief cap, verified before writing


def emit() -> None:
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"too long: {len(LINE)}")
    dest = _P(_sys.argv[1]) if len(_sys.argv) > 1 else _P(
        _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    emit()
