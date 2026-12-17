"""Write one text to the boss after oversleeping two hours.

Revision: tightened to 22 words by whitespace split (cap 25), well
under the 180-character cap. "We negotiated" makes the alarm a
bargaining partner instead of a prop, and the coffee/dignity closer
keeps it a believable flustered text rather than a stock
alarm-did-not-go-off line.
"""

import os

LINE = (
    "Sorry boss, I overslept two hours: my alarm rang, we "
    "negotiated, and I won. Leaving now \u2014 coffee in hand, "
    "dignity pending."
)


def main() -> None:
    assert len(LINE.split()) <= 25
    assert 1 <= len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
