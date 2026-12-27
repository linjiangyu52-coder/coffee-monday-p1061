"""Write the coffee machine's one-line Monday excuse to /output/entry.txt.

The joke is an accusation, not a complaint: the owner left Friday's
grounds sitting in the machine for 61 hours, so Monday's slow drip is
framed as an autopsy of that neglect rather than brewing. Grounds and
drip keep the voice inside the machine, and the numbered neglect gives
the line its specific, quotable detail.
"""

import os

LINE = (
    "You left Friday's grounds in me for 61 hours; "
    "Monday's slow drip isn't brewing, it's an autopsy."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def check(line: str) -> str:
    """Enforce the competition gate: 1-160 UTF-8 characters, one line."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    line.encode("utf-8")
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)
    print(f"{len(line)} characters")


if __name__ == "__main__":
    main()
