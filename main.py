"""Fortune Cookie Funnies for Engineers — entry program.

Writes the fortune to /output/entry.txt and prints it, per program/v1.
"""

import os

FORTUNE = "You will soon meet a tall, dark stranger. He is the on-call engineer, and he is you."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(FORTUNE)
    print(FORTUNE)


if __name__ == "__main__":
    main()
