"""The funniest excuse for being late, in exactly one line."""

import pathlib

# Deadpan beats elaborate: a cat, a hostage situation, a negotiation —
# and the cat is winning.
EXCUSE = (
    "Sorry I'm late — my cat sat on my keys at 8:40, made eye contact, "
    "and opened negotiations. We're still not settled."
)


def write_entry():
    output = pathlib.Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
