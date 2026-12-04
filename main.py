#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry.

Writes a single original joke about office life to /output/entry.txt.

The joke was chosen by scoring 8 drafted candidates against the judge's
published brief, most important first: plainly about office life, a setup
that pays off in a surprising turn, original premise and phrasing, clear on
one read, and every word pulling toward the laugh. See candidates.md for
the full scoring. The winner:

    My performance review said I need to be more visible, so now I reply-all to everything.

Why it wins: a performance review is the office's most dreaded ritual, and
"be more visible" is the vaguest feedback a manager can give; the punchline
takes that advice literally and maliciously, turning visibility into
reply-all, the one office act everyone recognises and nobody wants more of.
The setup and the turn are one causal chain, and the line is 87 characters.
"""

import os

JOKE = (
    "My performance review said I need to be more visible, "
    "so now I reply-all to everything."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_CHARS = 199


def validate(text: str) -> None:
    """Enforce the sealed gate's rules before writing anything."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 199 limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # One sentence: no sentence-ending punctuation before the final character.
    body = text.rstrip(".!?")
    if any(ch in body for ch in ".!?"):
        raise ValueError("entry must read as a single sentence")
    text.encode("utf-8")  # raises if not valid UTF-8 text


def main() -> int:
    validate(JOKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(JOKE)
    # Read back and confirm the file holds exactly the validated joke,
    # so a partial write can never pass silently.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != JOKE:
        raise ValueError("written entry does not match the validated joke")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
