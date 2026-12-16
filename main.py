"""Write one funny line: the bed's excuse for not letting its owner get up.

Chosen from 14 candidates scored pairwise against the judge's brief:
bed's own voice, sharp twist on first read, concrete bed-specific detail
(blanket, warm spot), wit and quotability, one English line <= 280 chars.
"""

import os

LINE = (
    "I didn't trap you — the blanket memorized your shape, promoted you "
    "to its emotional support human, and that warm spot would file a "
    "missing-person report if you left."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
