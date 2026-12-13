"""One deadpan excuse for being late, in a single line."""

import os

# Specific, absurd, deadpan — and short enough to land in two seconds.
LINE = (
    "Sorry, my cat sat on my keys at 8:40, made eye contact, "
    "and opened negotiations."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
