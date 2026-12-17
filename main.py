#!/usr/bin/env python3
"""Write one straight-faced excuse for a one-line README."""

import os

LINE = (
    "I wrote 'works on my machine' because the honest README — it runs "
    "only when my laptop is bribed with an undocumented .env, three "
    "Python versions, and a folder called final_v2_REAL — read like a "
    "hostage note."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
