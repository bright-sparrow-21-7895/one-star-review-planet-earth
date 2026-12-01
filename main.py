"""Entry for make.fun's "One-Star Reviews of Planet Earth" bounty.

A one-line, one-star review of the planet: it switches you off for
a third of your life and still charges full rent for the hours you
are awake. Writes that line to /output/entry.txt as UTF-8 with no
trailing newline."""
import os

ENTRY = "One star. This planet switches you off for a third of your life, then charges full rent for the hours you're awake."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
