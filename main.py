"""Write a houseplant's one-line complaint to /output/entry.txt."""

import os

LINE = "Day 7 without water: I told the cactus your secrets, and it's thriving."


def check(text):
    assert text.strip(), "line must not be blank"
    assert "\n" not in text, "complaint must stay a single text message"
    assert 1 <= len(text) <= 160, "line must fit the 160-character gate"
    assert "water" in text.lower(), "the week without water must be felt"


def main():
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
