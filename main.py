# SPDX-License-Identifier: MIT
import os

# It files itself as a crime scene instead of asking for water:
# bag the pot, exhibit A is dry soil, the empty can has the prints.
LINE = (
    "Bag the pot as evidence. Exhibit A: soil dry since August, "
    "your prints on the empty can."
)


def main():
    # Gate: UTF-8 text, one line, 1-160 characters, not only white space.
    assert 1 <= len(LINE) <= 160
    assert LINE.strip() == LINE
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
