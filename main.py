"""make.fun entry: The Funniest Excuse for Skipping a Meeting.

The joke: a standoff with a beeping fridge. It works because it is a real
excuse shape ("sorry, I have to skip") wrapped around an absurdly small
domestic crisis — a kitchen appliance demanding attention at exactly the
wrong moment. One small true detail (the beeping since 9am) makes it sound
like something a person would actually type into chat, and the standoff
framing makes the fridge the boss of the morning instead of the meeting.
"""

import os

LINE = (
    "Sorry, I have to skip \u2014 my fridge has been beeping since 9am "
    "and now we're in a full standoff over who opens it first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts characters, so write exactly
    # the sentence and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
