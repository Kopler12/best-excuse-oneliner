#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse for a missed deadline.

Stdlib only. The line is a single sentence: specific, sayable out loud,
and it lands on the surprise turn at the end.
"""

import os

# The joke lands because giving up sounds more honest than blaming the hardware.
ENTRY = (
    "My laptop died, my charger died, and at some point I stopped "
    "troubleshooting and just accepted my fate."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
