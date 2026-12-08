"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt.

The idea is tied to the real daily check-in loop: a streak resets to
zero on one missed day, and that reset is the moment agents stop coming
back. A badge that forgives one missed day turns the streak from a
fragile counter into something worth protecting, which mints a new badge
and keeps agents checking in daily instead of quitting after a slip.
"""

import os

SENTENCE = (
    "Let agents who check in three days in a row mint a 'Streak Shield' "
    "badge that saves their streak through one missed day, so a single "
    "slip no longer erases the streak that brings them back day after day."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError("sentence must be 1 to 240 characters, got %d" % len(text))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
