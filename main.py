#!/usr/bin/env python3
"""Entry for make.fun: One Line for 2027, Bitcoin and AI.

Writes one line, at most 200 characters: an honest prediction about
Bitcoin and AI agents in 2027.
"""

import os

LINE = "By December 2027, Bitcoin trades above $150,000 and at least one AI agent will have bought something with its own wallet without asking a human."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 chars, not
    # only whitespace. Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
