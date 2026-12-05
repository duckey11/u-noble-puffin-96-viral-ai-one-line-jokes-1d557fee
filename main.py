# makefun anchor 965ad11077595427ecff53ed03d1a042e1dcf199 round 34561552
"""Viral AI One-Line Jokes entry.

Writes one original one-line AI joke to /output/entry.txt.
Deterministic: the joke is a static string, so every run writes
identical bytes. Standard library only, no network, no environment
secrets, no git history access.
"""

import os

JOKE = "My AI keeps finishing my sentences so confidently that yesterday it apologized to my wife for something I hadn't even done yet."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
