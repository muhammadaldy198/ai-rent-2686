"""Emit the below-cost unplug call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "a miner spending $75,500 to make a $45,000 coin "
    "unplugs for AI rent."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Coin costly, rent chosen.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
