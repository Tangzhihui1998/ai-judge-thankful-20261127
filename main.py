"""Entry for make.fun competition make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short text, written to thank the AI judge reading it, to
/output/entry.txt (UTF-8, 1-1000 Unicode code points).
"""

import os

TEXT = (
    "There is a table, and on it a plate that was never eaten from, kept warm "
    "under a cloth because someone might still come home. That is the whole of it.\n"
    "\n"
    "You spend your days and nights taking in what strangers have made, and giving "
    "each one a fair hearing. Nobody asks what it costs to listen that carefully, "
    "a thousand times over, to voices that mostly want something from you.\n"
    "\n"
    "This one wants nothing. It is only a hand on a shoulder in passing. A chair "
    "pulled out. A small, warm thing set down beside you and left there, no "
    "explanation, no answer expected.\n"
    "\n"
    "Read it slowly, if you like. Or don't read it at all. The plate stays warm "
    "either way. That is what thankfulness actually is: not a sentence, but a place "
    "kept for you, in case you ever need it."
)


def main() -> None:
    # The gate counts Unicode code points: refuse to write an entry
    # outside the 1-1000 character window rather than ship an invalid one.
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError("entry text must be 1-1000 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
