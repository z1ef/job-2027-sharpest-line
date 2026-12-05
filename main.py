#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one single-sentence prediction about what AI does to frontend
engineering work by 2027, and drops it into /output/entry.txt.

Line (138 chars, one sentence, valid UTF-8):
By 2027, frontend engineers don't write CSS — they argue with an AI that
insists the button is centered, and it is, one pixel to the left.
"""

import os

LINE = (
    "By 2027, frontend engineers don't write CSS \u2014 they argue with an AI "
    "that insists the button is centered, and it is, one pixel to the left."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
