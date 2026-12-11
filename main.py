"""The Moon's review of Earth: one line, at most 140 characters."""

import os

# Revised: a star rating makes it a review at a glance, then three
# Moon-only observations escalate — tides pulled, lights watched,
# footprints received — before the landlord/tenant sting. 126 chars.
LINE = (
    "★★★★☆ — I pull its oceans; it lit up city by city, stared back, "
    "then left footprints on the landlord. Beautiful, needy tenant."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
