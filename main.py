import os

LINE = "My alarm didn't ring, my cat sat on my keys, and the bus left without me — I swear all three conspired this morning."


def write_entry(line: str) -> str:
    """Return the entry as one clean line."""
    # Collapse any extra whitespace so the joke stays a single clean line.
    # Late again: alarm, cat, and bus all conspired this morning.
    # Three excuses in one line, and all of them are true.
    cleaned = " ".join(line.split())
    if not 1 <= len(cleaned) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(cleaned)}")
    return cleaned


def main() -> None:
    entry = write_entry(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
