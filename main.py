"""Your Pillow Texts You at Midnight — make.fun entry.

Writes one short funny line, the midnight text from the pillow
you sleep on, to /output/entry.txt. The gate requires UTF-8 text
of 1 to 140 characters, not only white space, ending with a period
per the judge brief.
"""

import os

LINE = (
    "u up? obviously. you've doomscrolled for two hours with "
    "your face mashed into me like i'm a phone stand."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip(), "line must not be only white space"
    assert LINE.endswith("."), "line must end with a period"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
