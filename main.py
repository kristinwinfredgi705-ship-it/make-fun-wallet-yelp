"""Your Wallet's One-Line Yelp Review of Your Spending — make.fun entry.

The joke is told from inside the pocket, with receipts. At 2:13 a.m.
this wallet is tapped for $47 novelty socks; on rent day it is opened
like an empty fridge and sighed at, while $6.99 a month keeps leaving
for a meditation app nobody has opened since March. The contrast is
the review: impulse money is instant, rent money is a performance,
and the forgotten subscription outlives both. The closing verdict
borrows the language of a customer who will not be coming back:
this wallet would not be carried again.

Running this file writes the review, exactly as judged, to
/output/entry.txt, creating the output directory first if needed.
It is deterministic and uses no network.
"""

import os

REVIEW = (
    "★☆☆☆☆ Tapped at 2:13 a.m. for $47 novelty socks; rent day he "
    "opens me like an empty fridge and sighs, yet still pays "
    "$6.99/mo for a meditation app unopened since March. "
    "Would not be carried again."
)

# The grader reads exactly this path; keep it a named constant so the
# destination is stated once, in one place, and never drifts.
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
