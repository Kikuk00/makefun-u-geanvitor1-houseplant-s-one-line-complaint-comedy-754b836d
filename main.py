"""Houseplant's One-Line Complaint: Comedy Sprint.

Joke craft: the plant texts like a neglected roommate keeping receipts.
A named owner (Brenda), a day count, and two escalating indignities
(drinking its own dew, confiding in the cactus) build to a self-image
punchline, then a final either/or demand lands as its own sentence.
"""

import os

# "Legally" beats "basically": the plant is not just dry, it has
# paperwork. The coffin demand gives the menace a polite ultimatum.
LINE = (
    "Day 7 without water, Brenda. I drank my own dew, told the cactus "
    "my secrets, and now I'm legally a raisin with leaves. "
    "Send water or a tiny coffin."
)

assert 1 <= len(LINE) <= 160, len(LINE)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
