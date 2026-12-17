"""Write one text to the boss after oversleeping two hours.

24 words by whitespace split (cap 25), 136 characters (cap 180): the alarm negotiation
is the joke, and the coffee/dignity closer keeps it a believable
flustered text rather than a stock alarm-did-not-go-off line.
"""

import os

LINE = (
    "Sorry boss, I overslept two hours \u2014 my alarm went off, "
    "I negotiated, and apparently I won. Leaving now, coffee in "
    "hand, dignity pending."
)


def main() -> None:
    assert len(LINE.split()) <= 25
    assert 1 <= len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
