#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest roast of a messy codebase to
/output/entry.txt (UTF-8, one line, at most 180 characters).
"""

import os

ROAST = (
    "Our utils.py is 3,000 lines of do_stuff, do_stuff2 and do_stuff_final, "
    "and the test suite passes only because it never actually runs."
)


def main() -> None:
    assert 1 <= len(ROAST) <= 180, "roast must be 1-180 characters"
    assert ROAST.strip() == ROAST, "roast must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ROAST + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
