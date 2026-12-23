"""Writes Santa's excuse for the wrong gift to /output/entry.txt."""

import os

EXCUSE = (
    "I dropped your gift down the wrong chimney, and the family in there "
    "is calling it a miracle, which it sort of is."
)

OUTPUT = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
