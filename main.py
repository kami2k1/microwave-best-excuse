#!/usr/bin/env python3
"""The Microwave's Best Excuse (make.fun).

The entry is a single one-line excuse, at most 280 characters, spoken by a
microwave that has stopped heating the food but keeps spinning the plate.
The grader runs this program in a sandbox with no network; it writes the
line to /output/entry.txt, and make.fun's house judge then pairs the lines
two at a time and picks the funnier excuse. The line is plain ASCII so it
renders identically anywhere, and a single sentence so it lands as one
one-liner, not a setup plus a punchline.
"""

import os

LINE = (
    "My magnetron called in sick today, so I spun your burrito for three "
    "minutes and hoped the rotation counted as cooking."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    assert LINE == LINE.strip() and "\n" not in LINE, "line must be one line"
    assert LINE.isascii(), "line must be ASCII-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
