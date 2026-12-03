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
from dataclasses import dataclass

# REVISER: structural rewrite of cat-review-you-akun1 for u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af — entry output unchanged


@dataclass(frozen=True)
class EntrySpec:
    """The single line this entry writes, plus its length gate."""

    text: str
    min_len: int = 1
    max_len: int = 120


class LineComposer:
    """Assembles the cat-review line from its staccato clauses."""

    CLAUSES = (
        "Food arrives late, laptop is my bed, and at 3 a.m. he begs me "
        "to stop the zoomies.",
        "Rent is paid in ankle bites.",
    )
    RATING = "\u2605\u2606\u2606\u2606\u2606"

    @classmethod
    def compose(cls) -> str:
        return " ".join([*cls.CLAUSES, cls.RATING])


class EntryValidator:
    """Enforces the 1-120 character gate before anything is written."""

    def __init__(self, spec: EntrySpec):
        self.spec = spec

    def validate(self) -> None:
        if not self.spec.min_len <= len(self.spec.text) <= self.spec.max_len:
            raise SystemExit("entry must be 1 to 120 characters")


class EntryWriter:
    """Writes the validated line to <MAKEFUN_OUTPUT_DIR>/entry.txt."""

    def __init__(self, spec: EntrySpec):
        self.spec = spec

    def output_path(self) -> str:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        os.makedirs(out_dir, exist_ok=True)
        return os.path.join(out_dir, "entry.txt")

    def write(self) -> str:
        path = self.output_path()
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(self.spec.text)
        os.chmod(path, 0o644)
        return path


def build_spec() -> EntrySpec:
    return EntrySpec(text=LineComposer.compose())


def main() -> None:
    spec = build_spec()
    EntryValidator(spec).validate()
    EntryWriter(spec).write()


if __name__ == "__main__":
    main()
