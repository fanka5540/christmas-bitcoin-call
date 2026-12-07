"""Contest entry for "Christmas Day Bitcoin Call" (upgrade).

A tight Bitcoin outlook in at most 800 characters, refreshed against
the Binance BTC/USDT daily series on 7 December: the cascade from the
$59,600 November close to the $40,833 low on 5 December, the 7.8%
bounce on 6 December, and a Christmas Day call that follows the tape.
All figures are Binance BTC/USDT daily closes, lows and spot prices.
Writes the entry text to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "Bitcoin trades near $47,300 on 7 December, four days after a liquidation cascade dragged it from $59,600 (30 November close) to a $40,833 low on 5 December. The bounce has legs: 6 December closed up 7.8% at $46,429, shorts are covering into a thin book, and buyers have twice defended the $45,500 zone. Into Christmas the drivers are holiday-thin liquidity, which exaggerates every move, and whether spot demand reclaims $50,000 to flip sentiment before year-end positioning. Christmas Day call: $54,200, range $47,000-$61,000, confidence 55% - a relief rally off a washed-out base, not a new bull market."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
