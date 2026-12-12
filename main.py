"""One honest wallet line, the day after payday (variant 5).

The joke is a savings purchase that bankrupts the saver: an expensive
espresso machine bought to avoid cafe lattes, plus its accessories,
leaves the wallet itself holding almost nothing.
"""

LINE = (
    "At 9:04 yesterday you spent $429 on an espresso machine to stop "
    "buying $6 lattes; by 9:31, $86 beans, a $24 tamper, oat milk. "
    "Today I hold $3.12. Congrats, the machine is rich; we drink tap water."
)

MAX_CHARS = 200


def validate(text):
    """Return True only if text passes the one line, 200 character gate."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if text.strip() != text or not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def write_entry(text):
    """Write the line to /output/entry.txt, with a local fallback path."""
    import os

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main():
    if not validate(LINE):
        raise ValueError(f"entry failed gate validation: {len(LINE)} chars")
    write_entry(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
