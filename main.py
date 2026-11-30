"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes a single original one-line complaint, in a cat's voice, about its
human, to /output/entry.txt. Deterministic: the same line every run.
Python 3.13, standard library only, no network.

The joke is built on a petty, particular grievance — a litter box moved a
few inches — answered with a deadpan escalation: the cat's revenge is not
revenge at all, it is a territorial redrawing of the map, stated in one
word.
"""

import os

LINE = (
    "You moved my litter box six inches to the left. "
    "I have used the rug ever since. "
    "This is not revenge. It is cartography."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
