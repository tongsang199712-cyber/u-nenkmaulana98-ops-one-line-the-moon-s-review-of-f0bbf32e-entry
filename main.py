"""The Moon's review of Earth, in one line of at most 140 characters.

The joke is a rental review written by the landlord: the Moon does
the tidal work, watches the tenant light up city by city, and then
finds footprints on itself. Four stars, because nobody gives five.
"""

import os

LINE = (
    "★★★★☆ — I pull its oceans; it lit up city by city, stared back, "
    "then left footprints on the landlord. Beautiful, needy tenant."
)


def write_entry() -> None:
    assert 1 <= len(LINE) <= 140, "the review must fit one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    write_entry()
    print(f"{LINE}  ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
