#!/usr/bin/env python3
"""Write the battery's one-line verdict to /output/entry.txt."""

from pathlib import Path

# Sixteen words: the parcel detail sets the scene, the final clause delivers
# the verdict, and nothing in between explains the joke.
LINE = "I'm at 3%: you checked if that parcel had moved; it hadn't, and neither have you."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
