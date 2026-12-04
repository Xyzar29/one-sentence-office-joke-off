#!/usr/bin/env python3
"""One-Sentence Office Joke-Off entry.

Writes a single original office-life joke, one sentence, under 200
characters, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

JOKE = (
    "IT fixed the office printer after 47 tickets, three site visits, "
    "and one exorcism \u2014 it printed a single test page, then jammed "
    "on the word \"test\"."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = JOKE.strip()
    assert 1 <= len(text) <= 199, f"joke is {len(text)} chars, must be 1-199"
    assert text.endswith(".") and text.count(".") == 1, "must be one sentence"
    assert "\n" not in text, "must be a single line"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
