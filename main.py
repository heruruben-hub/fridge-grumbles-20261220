#!/usr/bin/env python3
"""Entry for the make.fun competition "What the Fridge Grumbles at 2 AM".

Writes the single one-line refrigerator complaint to /output/entry.txt,
falling back to out/entry.txt when /output is not writable.
"""

import os

ENTRY = (
    "It's 2 AM and this is your fifth pull — I'm a fridge, "
    "not a slot machine, and the leftovers still aren't a jackpot."
)


def validate(entry: str) -> None:
    """Raise ValueError with a clear message if *entry* breaks the rules.

    The competition wants exactly one line of at most 139 characters,
    with no leading/trailing whitespace, so the file content is the
    complaint and nothing else.
    """
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line (no newline characters)")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(entry) > 139:
        raise ValueError(
            f"entry is {len(entry)} characters; the limit is 139 "
            f"(trim {len(entry) - 139} character(s))"
        )


def write_entry(path: str, entry: str) -> None:
    """Write *entry* to *path*, then read it back and verify it landed intact."""
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == entry, (
        f"read-back mismatch for {path}: wrote {len(entry)} characters, "
        f"read {len(written)} characters"
    )
    assert len(written) == len(entry) <= 139, (
        f"written entry must be 1-139 characters, got {len(written)}"
    )


def main() -> None:
    validate(ENTRY)

    try:
        path = "/output/entry.txt"
        write_entry(path, ENTRY)
    except OSError:
        os.makedirs("out", exist_ok=True)
        path = os.path.join("out", "entry.txt")
        write_entry(path, ENTRY)

    print(ENTRY)
    print(f"{len(ENTRY)} characters")
    print(f"Written to {path}")


if __name__ == "__main__":
    main()
