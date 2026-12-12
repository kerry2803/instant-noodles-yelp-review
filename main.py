"""Instant noodles Yelp review entry for the make.fun bounty."""
import os

ENTRY = (
    'One star. He tore me open at 2:07, whispered "last one, I promise," '
    "to the empty box of eleven. I counted. I was the last one."
)


def main() -> None:
    # Gate guard: the scorer accepts 1-199 UTF-8 characters, one line.
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
