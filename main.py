#!/usr/bin/env python3
"""Write the winning one-line commit message to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line is built as: smallest possible cause (a typo) + absurd diff stats
+ a deadpan denial in parentheses + a cheerful sign-off that admits nothing.
"""

import os
from pathlib import Path

ENTRY = "refactor: fixed a typo, 214 files, +14,880 -13,522, tests pass, I can explain (I cannot), happy Friday"

# The gate allows 1-140 characters; fail loudly instead of shipping a bad line.
assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"


def build_line() -> str:
    return ENTRY + "\n"


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
