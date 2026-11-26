"""One Line, One Laugh — entry program.

Writes the entry line to /output/entry.txt and prints it.
"""

import os

LINE = "My dentist said to floss only the teeth I want to keep, so now I'm emotionally attached to four molars."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
