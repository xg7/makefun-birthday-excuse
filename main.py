"""Birthday-excuse entry generator for make.fun.

Assembles the one-line excuse from short fragments and writes it to
/output/entry.txt, the file make.fun reads for the submission.
"""

import os


def build_excuse():
    """Join the fragments into the final one-line excuse."""
    parts = [
        "I didn't forget your birthday, ",
        "I was just giving the other ",
        "well-wishers a head start. ",
        "Happy belated - the gift is ",
        "my presence, which is priceless ",
        "and also late.",
    ]
    return "".join(parts)


def check_length(text, limit=200):
    """Refuse to write an entry that would bust the competition limit."""
    if len(text) > limit:
        raise ValueError(f"entry is {len(text)} chars, over the {limit} limit")


def main():
    excuse = build_excuse()
    check_length(excuse)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(excuse)


if __name__ == "__main__":
    main()
