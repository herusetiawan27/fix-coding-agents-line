# SPDX-License-Identifier: MIT
"""Write the coding-agent system-prompt line to /output/entry.txt."""
import os

ENTRY = (
    "Never invent an API or claim done untested: grep the code/docs for "
    "each call, run the failing test and neighboring tests before and after "
    "the smallest fix, and report what you could not verify."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
