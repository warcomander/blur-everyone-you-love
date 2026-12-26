import os

LINE = (
    "In 2030, your glasses will blur your ex for $4.99 a month; "
    "the free plan blurs everyone you love and leaves him in HD."
)


def main():
    # One plain-text line, 1-180 chars, exactly as the gate requires.
    # Written verbatim, no trailing newline, so the judge reads one line.
    assert 1 <= len(LINE) <= 180 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
