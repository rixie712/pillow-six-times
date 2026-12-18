"""Pillow's Alibi entry, revised after team review.

Pillow voice inside the 160-character cap: the defence is the six
rounds of 'five more minutes' the sleeper asked for.
"""

import os

LINE = (
    "I did not make you late; you hugged me, sighed happily, "
    "and asked for five more minutes six times."
)


def main() -> None:
    # Guard edit in the submit session: the six rounds of five more
    # minutes are the alibi, and the cap is 160 characters.
    assert LINE == LINE.strip() and "six times" in LINE
    assert "\n" not in LINE and len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
