#!/usr/bin/env python3
"""ETH Tomorrow forecast entry.

Writes one short, original ETH forecast for tomorrow (7 Dec 2026) to
/output/entry.txt: a price call, the thesis behind it, and a checkable
invalidation level. Researched 6 Dec 2026 ~07:30 WIB: ETH ~$1,336 after
the 5 Dec flush to $1,243.
"""

import os

ENTRY = (
    "CALL: ETH bounces to $1,400-$1,420 tomorrow (7 Dec) and closes near "
    "$1,390, up from ~$1,336 today. THESIS: the 5 Dec flush to $1,243 was "
    "a liquidation cascade - leveraged longs wiped, not spot holders "
    "selling - and the snap-back to $1,336 shows forced selling is "
    "exhausted. With thin spot supply above $1,360, short covering and "
    "dip buyers push price back toward the $1,400 breakdown zone before "
    "sellers re-emerge. INVALIDATION: an hourly close below $1,300 - "
    "that means spot selling, not leverage, is driving the tape and the "
    "bounce is wrong."
)


ENTRY_PATH = os.environ.get("ENTRY_PATH", "/output/entry.txt")


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-600 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars, must be 1-600"
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
