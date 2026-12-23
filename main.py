#!/usr/bin/env python3
"""One word for the current Wi-Fi speed, plus a note of at most eight words.

The word is "Tectonic": the connection is not stopped, exactly. Like a
continental plate, it moves at a pace best measured in years, which is
what the six-word note concedes with maximum pettiness.
"""

import os
from pathlib import Path

WORD = "Tectonic"
NOTE = "My download moved, technically, this year."
ENTRY = f"{WORD}. {NOTE}"


def main() -> None:
    # The grader mounts /output as the only writable directory. The
    # environment override exists solely so the same program can be
    # graded locally where /output is not writable.
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
