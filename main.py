"""Writes Santa's excuse for the wrong gift to /output/entry.txt."""

import os

EXCUSE = (
    "The cookies at the last house were still warm, "
    "so I rushed off and left your guitar with a labrador."
)

OUTPUT = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
