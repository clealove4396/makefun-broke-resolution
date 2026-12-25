"""The Resolution I Already Broke.

The ENTRY constant below is the submitted text verbatim: one line naming
a New Year's resolution already broken, and how it broke. It must stay
on one line and at most 160 characters. Running this module validates
ENTRY and writes it, UTF-8 encoded, to the output entry file.
Deterministic, no network, no dependencies.
"""
import os

ENTRY = (
    "Resolution: quit doomscrolling. Broke it 12:01am Jan 1, reading "
    "'12 ways to stop doomscrolling.' Tip 9 said 'put the phone down.' "
    "I liked it. Still scrolling."
)


def validate_entry(entry):
    """Return entry unchanged if it is one non-empty line, <=160 chars."""
    if not entry:
        raise ValueError("ENTRY must be non-empty")
    if entry != entry.strip():
        raise ValueError("ENTRY must not have leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line")
    if len(entry) > 160:
        raise ValueError(f"ENTRY is {len(entry)} chars; limit is 160")
    return entry


def main():
    validate_entry(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        print("note: /output unavailable, falling back to ./output/entry.txt")
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
