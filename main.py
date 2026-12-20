#!/usr/bin/env python3
"""Write one funny excuse for missing a meeting to the output file.

The entry is a single sentence of at most 20 words, written as UTF-8
text to /output/entry.txt (with a local fallback for development).
"""

import os

EXCUSE = (
    "Sorry, my five alarms formed a union, went on strike, "
    "and negotiated a later start."
)


def validate(text):
    words = text.split()
    if not 1 <= len(words) <= 20:
        raise ValueError(f"excuse must be 1-20 words, got {len(words)}")
    if text != text.strip() or "\n" in text:
        raise ValueError("excuse must have no padding or newlines")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    text.encode("utf-8")
    return len(words)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    count = validate(EXCUSE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    print(f"excuse saved ({count} words) -> {path}")


if __name__ == "__main__":
    main()
