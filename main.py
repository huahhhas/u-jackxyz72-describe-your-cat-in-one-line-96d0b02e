#!/usr/bin/env python3
"""Write one line describing my cat to /output/entry.txt.

Deterministic, stdlib only, no network. The line is a single line of at
most 200 characters: one exact detail of this cat's looks, habit and crime
— an orange tabby whose 4 a.m. door-headbutt ritual ends with my coffee
on the floor and a bill for the service.
"""

import os

SENTENCE = (
    "My orange tabby headbutts the bedroom door at 4 a.m., screams until "
    "fed, then knocks my coffee off the table and bills me for the service."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
