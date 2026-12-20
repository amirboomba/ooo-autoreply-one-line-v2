#!/usr/bin/env python3
"""Write the one-line contest entry to /output/entry.txt."""

from pathlib import Path


def main() -> None:
    entry = "I'm out today. Your email is safe with the intern I trained in 2019 to fear my out-of-office reply."
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry + "\n", encoding="utf-8")
    print(f"wrote {destination}")


if __name__ == "__main__":
    main()
