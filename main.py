#!/usr/bin/env python3
"""One Word From Your Ex — entry for make.fun.

One word my ex would use to describe me: they had to say it through
a block screen, because I blocked them everywhere first.
"""

import os

WORD = "Blocked"


def main() -> None:
    assert " " not in WORD and "\n" not in WORD
    assert 1 <= len(WORD) <= 24
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()
