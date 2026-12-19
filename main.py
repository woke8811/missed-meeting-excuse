#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting.

Writes one English sentence of at most 20 words to /output/entry.txt:
the excuse an employee gives after completely forgetting the meeting.
"""
import os

TEXT = (
    "Sorry, I was in a meeting with myself about why I keep missing "
    "meetings, and it ran long."
)
MAX_WORDS = 20
CAP = 150

# One sentence, no padding, so the judge sees exactly the excuse.
assert "\n" not in TEXT
assert TEXT.strip() == TEXT
assert TEXT.count(".") == 1 and TEXT.endswith(".")


def main():
    words = TEXT.replace(",", " ").replace(".", " ").split()
    assert 1 <= len(words) <= MAX_WORDS, f"{len(words)} words over {MAX_WORDS}"
    assert 1 <= len(TEXT) <= CAP, f"{len(TEXT)} chars over cap {CAP}"
    # Revision: print the counts so a hand run shows the headroom.
    print(f"missed-meeting-excuse: {len(words)}/{MAX_WORDS} words, {len(TEXT)}/{CAP} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
