"""GPS one-liner entry: the enthusiastic cornfield shortcut.

Writes a single joke line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt.
"""

import os

LINE = "I have found a shorter route. It is through this cornfield, and I am very excited about it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
