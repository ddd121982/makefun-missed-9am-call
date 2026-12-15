"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Variants considered:
1. Sorry, my calendar invite opened a second meeting and I attended
   the empty one.
2. I was on mute in the wrong room, nodding at nobody for half an
   hour.

Picked the submitted line: a believable this-morning mishap with
concrete evidence (joined at 8:59, 40 minutes), no alarm-clock,
traffic or oversleeping cliche, inside the 120-char cap.
"""

import os

ENTRY = (
    "Sorry I missed the 9 a.m. call \u2014 I joined at 8:59 and "
    "presented 40 minutes to my own frozen nod."
)
MAX_CHARS = 120


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert "\x00" not in text, "entry must be plain UTF-8 text"
    # Revised after running: keep 8:59 / 40 minutes, the precise
    # evidence makes the excuse believable enough to sting.
    assert "8:59" in text and "40 minutes" in text


def write_entry(text):
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    return out_path


def main():
    validate(ENTRY)
    out_path = write_entry(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
