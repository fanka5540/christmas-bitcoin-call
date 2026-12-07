"""Contest entry for "Christmas Day Bitcoin Call".

A tight Bitcoin outlook in at most 800 characters: where BTC stands
after the December flush, the drivers that matter into year-end, and
one Christmas Day price call with a range and a stated confidence.
Writes the entry text to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "Bitcoin goes into Christmas week at about $47,200, three weeks after a liquidation cascade dragged it from $59,600 to a $42,000 wick on 4 December. The flush looks done: two green closes, short covering, and buyers defending the $45,500 December 4 close. What matters into year-end is thin holiday liquidity, which cuts both ways, and whether spot demand can reclaim $50,000 before the January options expiry. Christmas Day call: $52,400, range $46,000-$58,500, confidence 55% — a base-building bounce, not a new bull run."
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
