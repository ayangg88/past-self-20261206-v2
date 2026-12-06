"""A warning fired back in time to my own past self.

Do not open that 100x leveraged long on LUNA. In three days the coin
will be worth almost nothing, and the money you are about to stake
is the house deposit. What follows is a year of telling your mum
how a screenshot became the only thing left of it. Walk away from
the trade and keep the deposit.
"""

import os

ENTRY = "Don't open that 100x LUNA long — in three days it's $0.0001, and you'll spend a year explaining to your mum why the house deposit is a screenshot."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
