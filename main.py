"""One Bold Line: Crypto and AI Predictions for 2027.

Writes the entry's single prediction line to /output/entry.txt.

Revision: the prediction is anchored on four checkable specifics —
a date, a first, a loan size, and the collateral contrast — so the
boldness stays falsifiable instead of drifting into a slogan; the
written line itself is unchanged.
"""

import os

LINE = (
    "By December 2027, DeFi's first uncollateralized $1M loan will go to an "
    "AI agent \u2014 its public repayment history will beat a human credit "
    "score, while humans still post 150% collateral."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
