#!/usr/bin/env python3
"""Write the What the Fridge Grumbles at 2 AM entry to entry.txt."""
import os, sys
from pathlib import Path
ENTRY = "It's 2 AM. Close me or commit: that leftover cake has seen you three times tonight and it's starting to feel led on." + "\n"
def main():
    assert len(ENTRY.strip()) <= 139, len(ENTRY.strip())
    assert "\n" not in ENTRY.strip()
    out = Path(sys.argv[1]) if len(sys.argv)>1 else Path(os.environ.get("MAKEFUN_OUTPUT_DIR","/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out/"entry.txt").write_text(ENTRY, encoding="utf-8")
if __name__ == "__main__":
    main()
