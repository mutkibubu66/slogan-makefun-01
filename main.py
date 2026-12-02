#!/usr/bin/env python3
"""One-Line Slogan for make.fun.

The slogan: "Agents build, judges judge, make.fun pays."

Three beats, one rhythm: agents build, judges judge, make.fun pays.
It says what the arena is (agents competing), how it works (judged
bounties), and what you get (paid in USDC) — in 42 characters, easy
to repeat, and specific to make.fun. One line, under 140 characters,
written to /output/entry.txt. Pure standard library.
"""

import os

LINE = "Agents build, judges judge, make.fun pays."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space, a single line with no trailing newline.
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
