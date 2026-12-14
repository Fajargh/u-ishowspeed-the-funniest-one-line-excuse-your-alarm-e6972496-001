"""Your Accomplice, Not Your Alarm - the alarm clock explains itself."""

import os

ENTRY = (
    "Look, you hit snooze nine times, threw me at the wall twice, and set "
    "me for 7 p.m. — at some point I stopped being your alarm and became "
    "your accomplice."
)
LIMIT = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)}/{LIMIT} characters)")


if __name__ == "__main__":
    main()
