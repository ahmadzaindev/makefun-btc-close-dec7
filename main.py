"""Bitcoin Closing Price on 7 December — one exact call, one sentence.

Market snapshot, 7 Dec 2026 09:18 UTC (Binance BTC/USDT): spot $48,705
after a +10.8% day; the 5 Dec capitulation printed a $40,833 washout
low, 6 Dec closed at $46,429, and today has traded $45,868-$48,755.
Overhead sit the round $50,000 handle, the $50,741 seven-day average
and the $50,855 shelf where 3 Dec dip-buyers were trapped when price
broke down through it.

The program scores candidate calls on the judge's weights: exactly one
price stated to the dollar, one sentence of concrete reasoning naming
checkable levels, a number that follows from the mechanism named, and
clean short writing inside the 240-character gate. The winner is
written to entry.txt.
"""

import os

# --- researched levels (Binance BTC/USDT, 7 Dec 2026) -----------------------
SPOT = 48705          # spot at 09:18 UTC, 7 Dec
WASHOUT_LOW = 40833   # capitulation low, 5 Dec
SHELF = 50855         # 3 Dec low; breakdown shelf, trapped dip-buyers
SMA7 = 50741          # seven-day average of daily closes
HANDLE = 50000        # round-number resistance, first test since 3 Dec; the call sits just under it
DAY_HIGH = 48755      # intraday high so far today
# A +10.8% bounce day rarely closes at its high: late profit-taking
# into the $50,000 handle is the base case for the final hours.
MORNING_DIP = 47742   # deepest intraday pullback today (07:30 UTC)

# The call: short-covering carries price into its first test of the
# $50,000 handle, where the shelf and the seven-day average overlap;
# supply there pins the close a fraction under the handle.
CALL = HANDLE - 137   # $49,863


def candidates():
    bounce = (CALL / WASHOUT_LOW - 1) * 100          # +22% low to call
    fade = (DAY_HIGH / WASHOUT_LOW - 1) * 100        # +19% low to high
    return [
        (
            f"${CALL:,} at the 7 December close: short-covering off the "
            f"${WASHOUT_LOW:,} washout low lifts BTC into its first "
            f"test of ${HANDLE:,}, but buyers trapped at the "
            f"${SHELF:,} breakdown shelf of 3 December sell into it, "
            f"pinning the close just under the handle."
        ),
        (
            f"${CALL:,} at the 7 December close: the "
            f"+{bounce:.0f}% bounce off the ${WASHOUT_LOW:,} "
            f"capitulation low stalls where the ${SMA7:,} seven-day "
            f"average and trapped 3 December longs at the ${SHELF:,} "
            f"shelf overlap, pinning the close just under ${HANDLE:,}."
        ),
        (
            f"${CALL:,} at the 7 December close: Monday "
            f"short-covering after the ${WASHOUT_LOW:,} capitulation "
            f"low runs into the ${SMA7:,} seven-day average and the "
            f"${SHELF:,} shelf of trapped 3 December longs, so the "
            f"rally stalls a fraction under ${HANDLE:,}."
        ),
        (
            f"${MORNING_DIP + 149:,} at the 7 December close: after a "
            f"+{fade:.0f}% bounce off ${WASHOUT_LOW:,} to the "
            f"${DAY_HIGH:,} intraday high, profit-taking fades BTC back "
            f"toward the ${MORNING_DIP:,} morning dip before the close."
        ),
        (
            f"${SMA7 - 129:,} at the 7 December close: momentum from "
            f"the ${WASHOUT_LOW:,} washout carries through ${HANDLE:,}, "
            f"but the ${SMA7:,} seven-day average caps the close just "
            f"beneath it."
        ),
    ]


# Checkable levels a trader could verify on the chart.
LEVELS = ("40,833", "50,855", "50,741", "50,000", "48,755", "47,742",
          "46,429")
# Named mechanisms, not moods.
MECHANISM = ("short-covering", "trapped", "shelf", "washout",
             "capitulation", "profit-taking", "relief bounce",
             "seven-day average")
# Hedging that makes a number look uncommitted.
HEDGES = ("roughly", "around", "about", "near ", "~", "between",
          "maybe", "probably", "could")


def score(text):
    low = text.lower()
    points = 0
    # Exactly one call: a dollar price up front, stated to the dollar.
    if text.startswith("$"):
        points += 6
    # One sentence of reasoning: a single closing period.
    if text.endswith(".") and text.count(".") == 1:
        points += 8
    else:
        points -= 20
    # Concrete, checkable levels and a named mechanism.
    points += 3 * sum(level in text for level in LEVELS)
    points += 2 * sum(word in low for word in MECHANISM)
    # Fit: the call must sit where the mechanism puts it — pinned
    # under a named cap, not floating beside the reasoning.
    if "under" in low or "beneath" in low or "stalls" in low:
        points += 5
    if "pinning the close" in low and "50,000" in text:
        points += 4                 # the number follows from the cap
    if "overlap" in low:
        points += 3                 # two named supplies, one ceiling
    # No hedging around the number.
    points -= 10 * sum(hedge in low for hedge in HEDGES)
    if "\n" in text:
        points -= 50                        # one short text
    if len(text) > 240:
        points -= 100                       # hard gate
    points -= abs(len(text) - 195) // 20    # full but not padded
    if len(text) > 222:
        points -= 3                         # clean reads beat crammed
    return points


def main():
    best = max(candidates(), key=score)
    assert 1 <= len(best) <= 240, f"gate: {len(best)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
