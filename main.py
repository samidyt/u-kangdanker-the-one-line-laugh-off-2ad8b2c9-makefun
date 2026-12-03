"""The One-Line Laugh-Off — make.fun bounty entry.

Writes one funny line of text to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace, exactly one line.
"""

import os
import sys

LINE = "I asked AI to write my eulogy. It tried to upsell me to the premium afterlife."


def main() -> None:
    line = LINE.strip()
    # Gate self-check: one line, 1-200 chars, non-blank.
    assert line, "entry line must not be blank"
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
