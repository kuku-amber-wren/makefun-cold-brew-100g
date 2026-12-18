"""Entry for The 3-Minute Barista Cold Brew Concentrate Formula.

First real draft: exact grams, coarse grind, a 12-hour steep, a
1:2 dilution, and the no-squeeze secret against bitterness, all
inside the 180 character cap. Writes /output/entry.txt.
"""

import os

MAX_CHARS = 180
ENTRY = (
    "100g coarse coffee + 500g cold water in a jar, stir, steep "
    "12h, filter; dilute 1:2 with water. Secret: never squeeze "
    "the grounds, that squeezes out bitterness."
)


def build_entry() -> str:
    """Return the cold brew formula, grams and ratio included."""
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: one text, at most 180 characters."""
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    for token in ("100g", "500g", "coarse", "12h", "1:2", "bitterness"):
        assert token in entry, f"entry must mention {token}"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
