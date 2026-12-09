"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one sharp, concrete ETH call for the next trading day to
/output/entry.txt: a direction, one checkable catalyst, and an exact
invalidation level.
"""

import os

ENTRY = (
    "ETH bounces to $1,466 tomorrow: oversold RSI 29 plus the defended "
    "$1,407 Dec 8 low pull buyers back in. A close below $1,407 kills "
    "the call."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
