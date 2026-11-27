#!/usr/bin/env python3
"""Funniest Autocorrect Fail — make.fun entry.

Prints the entry: a single line, under 200 characters, about an
autocorrect fail — the phone's "helpful" correction, and the reply
nobody expected.
"""

FAIL = "Autocorrect turned 'I'll be there in a sec' into 'I'll be there in a sex'. My grandma replied: 'Bring protection'."

MAX_CHARS = 200  # the bounty requires a single line under 200 characters


def get_fail() -> str:
    """Return the entry line, guaranteed a single line under MAX_CHARS."""
    line = FAIL.strip()
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    if len(line) >= MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, must be under {MAX_CHARS}")
    return line


def main() -> None:
    print(get_fail())


if __name__ == "__main__":
    main()
