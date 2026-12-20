#!/usr/bin/env python3
"""Write the refrigerator's 2 AM complaint to /output/entry.txt.

Revision notes: the first draft listed fridge contents like a narrator.
This version speaks as the fridge itself, in direct address: the repeated
door-opening, the unmoved chicken, the light mistaken for therapy, and the
expired mustard as the closing punch.
"""

from pathlib import Path

LINE = (
    "Yes, open me a fourth time — the chicken hasn't moved, my light "
    "won't heal you, and the mustard still predates your last breakup."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139, "line must be 1-139 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes((LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
