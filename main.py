"""Entry for the make.fun bounty "Delete Prod, Say Please".

Writes one short, polite, funny line -- the note left behind after
deleting the production database by mistake -- to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "Terribly sorry, prod is deleted. I've left tea, biscuits, "
    "and an apologetic sticky note where the database was."
)


def main() -> None:
    # One UTF-8 line, short and polite; keep it exact and within limits.
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
