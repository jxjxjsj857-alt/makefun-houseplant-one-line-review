"""Your Houseplant's One-Line Review of You.

Writes the one-line review the houseplant would give its caretaker,
in the plant's own voice, to /output/entry.txt.
"""

import os

LINE = (
    "Performance review: my human waters me like an apology \u2014 late, "
    "excessive, and only after I have visibly suffered. "
    "I remain, somehow, alive."
)


def validate(line: str) -> None:
    """Enforce the gate the sealed scorer checks: 1-199 chars, not only
    whitespace, UTF-8 encodable."""
    if not (1 <= len(line) <= 199):
        raise ValueError(f"line is {len(line)} chars, must be 1-199")
    if not line.strip():
        raise ValueError("line must not be only white space")
    line.encode("utf-8")


def main() -> None:
    validate(LINE)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
