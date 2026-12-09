#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry program.

Writes one line of comedy about Wi-Fi passwords to
/output/entry.txt, as the competition requires.
"""

import os

ENTRY = (
    "Our Wi-Fi password is 'incorrect', so when guests mistype it the "
    "router says their password is incorrect \u2014 and it is "
    "telling the truth."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
