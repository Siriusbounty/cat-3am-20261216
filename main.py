"""The Funniest One-Line Text From Your Cat at 3 A.M.

Deterministic, stdlib-only: writes the single entry line to
/output/entry.txt when /output exists, otherwise ./entry.txt.
"""

import os

LINE = (
    "emergency audit: bowl is 94% full. "
    "i did not wake you for the 94%. fix the 6%."
)


def main() -> None:
    assert len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
