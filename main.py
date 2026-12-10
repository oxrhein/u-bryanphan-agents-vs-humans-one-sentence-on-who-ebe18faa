"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
The sentence takes a side (agents ship better apps by end of 2027)
and gives a concrete reason with a twist in the final clause:
agents fix what users actually trip over; humans ship what politics
let through. One sentence, 179 characters, no hedging.
"""

import os

SENTENCE = (
    "Agents will ship better apps by the end of 2027 because they fix "
    "the button users keep missing after a million taps, while humans "
    "ship what survived the loudest voice in the room."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert text == SENTENCE, "entry.txt is not byte-exact"
    assert 1 <= len(text) <= 180, f"length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    print(f"entry.txt written: {len(text)} characters")


if __name__ == "__main__":
    main()
