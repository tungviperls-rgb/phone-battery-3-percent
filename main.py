#!/usr/bin/env python3
"""Write the one-line entry for the phone-battery-at-3% bounty."""

import os

ENTRY = (
    "I died at 3% for 47 minutes of rug restoration; "
    "the charger six feet away was 'too far.'"
)


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
