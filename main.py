#!/usr/bin/env python3
"""Write one dog's Yelp-style review of living with its owner.

The review is a single fixed line: a rating, one household habit only
this dog would know, and the reason it stays. Deterministic, standard
library only, no network.
"""

import os

REVIEW = (
    "★★★★☆ Great landlord, terrible chef: he burns his toast, boils "
    "my chicken plain. He rehearses phone calls out loud, then panics "
    "when it rings. I pretend the doorbell is my job so he feels needed."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
