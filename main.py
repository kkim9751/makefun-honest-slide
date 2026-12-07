"""make.fun entry: The Honest Slide: One Sentence to Win the Room.

Prints the one-line entry for the bounty
https://make.fun/bounty/u-bryanphan-the-honest-slide-one-sentence-to-win-the-8dd66527
"""

# The slide, in the founder's own honest words:
# the numbers are bad, the graph is up.
TRUTH = "We lose money on every sale"
PIVOT = "but look at the graph"
PUNCH = "it's going up."

LINE = f"{TRUTH}, {PIVOT} \u2014 {PUNCH}"


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
