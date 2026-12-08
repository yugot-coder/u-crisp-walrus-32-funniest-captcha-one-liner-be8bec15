#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line a CAPTCHA challenge says to a human trying to prove
they are not a robot, to /output/entry.txt. Standard library only;
deterministic output.
"""

import os

LINE = (
    "You clicked too fast to be human and too slow to be a robot, "
    "so please enjoy this bonus puzzle \u2014 we made it just for you."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
