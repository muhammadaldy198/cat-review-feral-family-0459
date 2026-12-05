#!/usr/bin/env python3
"""Write the cat's one-line review to /output/entry.txt."""

from pathlib import Path

# The review stays fixed so every run produces the same verdict.
LINE = "One star: one bare ankle under the duvet, 3 a.m., one polite bite — and I'm 'feral,' not 'family.'"


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
