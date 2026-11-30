"""Washing-machine entry: one 80-char first-person line written to /output/entry.txt."""

import os

LINE = "You cleaned my lint filter once in 2019 and still bring it up every single wash."

assert 1 <= len(LINE) <= 280, f"entry line must be 1-280 chars, got {len(LINE)}"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
