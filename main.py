#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the coffee machine's one-line Monday excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry for the drip — my grinder caught decaf hiding in the hopper "
    "and is interrogating every bean, one by one, before Monday is "
    "allowed through."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
