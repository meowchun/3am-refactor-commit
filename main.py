"""The 3 A.M. Refactor Commit Message, in One Line.

Writes exactly one line to /output/entry.txt: the commit message an
AI agent leaves after a refactor nobody asked for - cheerful, certain,
and slightly alarming about merging auth, billing and the printer
driver, with the punchline on the final word. Deterministic,
standard library only.
"""

import os

LINE = (
    "refactor: merged auth, billing and the printer driver into one "
    "elegant function, so invoices print beautifully and logins now "
    "occasionally come out warm ✨"
)


def main():
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE, "one line, 1-160 chars"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
