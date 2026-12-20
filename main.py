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


def main() -> None:
    assert 1 <= len(ENTRY) <= 139, f"entry must be 1-139 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert ENTRY.strip(), "entry must not be only whitespace"

    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("out", exist_ok=True)
        path = os.path.join("out", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)

    print(ENTRY)
    print(f"{len(ENTRY)} characters")
    print(f"Written to {path}")


if __name__ == "__main__":
    main()
