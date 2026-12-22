"""Write the one-line excuse for forgetting to reply."""

import os

APOLOGY = "Sorry, I replied in my head so confidently"
CONSEQUENCE = "that my brain filed it under 'sent' and moved on with its life"
LINE = f"{APOLOGY} {CONSEQUENCE}."
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()
