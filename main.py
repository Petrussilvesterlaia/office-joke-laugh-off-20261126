#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes one original one-line office joke to /output/entry.txt.

Deterministic: no input, no network, no randomness, no file reads.
The grader runs `python3 -P -s /bot/main.py` in a sandbox where the
filesystem is read-only except /output.
"""

JOKE = "I labelled my lunch with my name and someone ate it anyway — HR called it cross-functional collaboration."


MAX_CHARS = 140


def validate(text: str) -> None:
    """Check the joke before writing it out.

    One line only, at most MAX_CHARS characters, no trailing space,
    no control characters (a trailing newline is added by main()).
    """
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"joke is {len(text)} chars, over the {MAX_CHARS} limit")
    if not text or text.isspace():
        raise ValueError("joke must not be empty or only whitespace")
    if text != text.rstrip(" "):
        raise ValueError("joke must not end with a space")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("joke must not contain control characters")


def main() -> int:
    validate(JOKE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
