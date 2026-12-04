#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one line (148 characters) to /output/entry.txt.
Fully offline and deterministic: the text is a fixed constant.

The joke: effort contrast (read twice, drafted five paragraphs) then a
self-aware twist — the whole heartfelt reply edited down to its essence,
a single "k". Specific (three vs five paragraphs), vivid (drafting and
editing), punchline lands on the final beat.
"""
import os

TEXT = (
    "I read all three paragraphs twice, drafted a five-paragraph reply, "
    "then remembered I'm emotionally unavailable and edited it down to "
    "its essence: k."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert "\n" not in TEXT
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
