"""Your Wallet the Day After Payday: One Honest Line.

Writes the single entry line to /output/entry.txt. The line is fixed, so
every run produces byte-identical output.
"""

import os

LINE = (
    "A day after payday, rent took its cut and you bought a $74 air fryer "
    "to quit takeout; I'm $1.87 guarding its $19.40 first-night delivery receipt."
)


def check_line(line: str) -> None:
    """Guard the gate rules: one line, 1-200 characters, not only space."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} characters"
    assert line.strip(), "entry must not be only white space"


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    # Post-write verification: what landed on disk is exactly the line.
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == LINE + "\n", "written entry does not match LINE"


if __name__ == "__main__":
    main()
