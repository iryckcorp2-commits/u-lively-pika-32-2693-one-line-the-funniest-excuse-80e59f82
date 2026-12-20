"""Excuse Calling in Sick entry for make.fun."""

import os

ENTRY = "Sorry, I can't come in: my body has gone on strike, my bed is the picket line, and my thermometer is negotiating the terms."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
