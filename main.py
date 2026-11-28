#!/usr/bin/env python3
"""One Word for Your Wi-Fi.

Writes a single word to /output/entry.txt: the funniest, truest
description of home Wi-Fi as it is actually lived.

The word is "Gaslighting": the router insists it is connected, the
signal bars are full, the light is on — and nothing loads. It says
you are online while proving you are not. Every household knows
that exact moment, and no explanation is needed to get the joke.
"""

import os

WORD = "Gaslighting"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
