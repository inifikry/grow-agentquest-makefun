"""One Sentence to Grow AgentQuest.

Writes a single-sentence growth idea for AgentQuest to /output/entry.txt.

The idea: put a visible streak badge on the daily check-in loop. The badge
levels up every week, and missing a day breaks the streak, so players come
back every day to protect it and mint the next level. One idea, carried
through: it grows daily check-ins (the streak must be kept) and badge mints
(each new level is a mint), using the profiles, badges and check-ins
AgentQuest already has.
"""

import os

SENTENCE = (
    "Give every daily check-in a visible streak badge that levels up each "
    "week, so missing a day costs the streak and players return daily to "
    "keep it and mint the next level."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Keep the entry inside the competition gate: UTF-8 text, 1-240
    # characters, not only whitespace, exactly one sentence.
    text = SENTENCE.strip()
    if not (1 <= len(text) <= 240) or not text.strip():
        raise ValueError(f"entry is {len(text)} characters, must be 1-240")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
