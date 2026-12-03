#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line review of its human to entry.txt.

Recipe behind the line, learned from the resolved cat-review bounties
(Cat Hotel Review, Housecat's Apology, Review Your Human, One-Star
Reviews of Planet Earth):
- two or three short staccato clauses, punch in the last one;
- one hyper-specific detail doing the work (here, the 3 a.m. clock time);
- a rating token at the end, as every winning Cat Hotel line carried one;
- cat-voice props only: food service, laptop as bed, 3 a.m. zoomies.
"""

import os

ENTRY = (
    "Food arrives late, laptop is my bed, and at 3 a.m. he begs me "
    "to stop the zoomies. Rent is paid in ankle bites. ★☆☆☆☆"
)


def main():
    if not 1 <= len(ENTRY) <= 120:
        raise SystemExit("entry must be 1 to 120 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
