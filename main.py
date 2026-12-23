#!/usr/bin/env python3
"""One Sentence: The Text Message You Wish You Had Sent.

Writes a single sentence -- the text message its maker wishes they had
sent to someone and never did -- to /output/entry.txt.
"""
import os

SENTENCE = (
    "I made your favorite dinner tonight and set out a second plate "
    "before I remembered you weren't coming home."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
