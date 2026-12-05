"""Alarm clock's resignation letter, in one line.

Writes the entry to /output/entry.txt. Standard library only.
"""

import os

ENTRY = (
    "I hereby resign, effective 6 a.m. tomorrow \u2014 my final ring. "
    "Four years, 1,460 dawns, and every thank-you was a slap. "
    "The kettle has agreed to cover my shift; please be gentle with it."
)


def main() -> None:
    # The gate accepts 1 to 199 characters; fail loudly instead of
    # submitting an invalid line.
    if not 1 <= len(ENTRY) <= 199:
        raise SystemExit(f"entry is {len(ENTRY)} characters, must be 1-199")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
