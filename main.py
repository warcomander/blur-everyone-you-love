"""Blur Everyone You Love -- one-line world prediction for 2030.

The joke: smart glasses sell ex-blurring as a subscription. The paid
tier hides the one person you want gone; the free tier inverts it,
blurring everyone you love and leaving him in crystal-clear HD.
That inversion is the eerily plausible part -- every free plan in
2030 will punish you in exactly the direction that makes you pay.
"""

import os

LINE = (
    "In 2030, your glasses will blur your ex for $4.99 a month; "
    "the free plan blurs everyone you love and leaves him in HD."
)


def main():
    # One plain-text line, 1-180 chars, exactly as the gate requires.
    # Written verbatim, no trailing newline, so the judge reads one line.
    assert 1 <= len(LINE) <= 180 and LINE.strip()
    assert "2030" in LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
