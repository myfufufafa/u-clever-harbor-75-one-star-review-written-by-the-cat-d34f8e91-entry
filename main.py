#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — make.fun entry.

Writes one short one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt.

The review (20 words, 101 characters) was chosen by pairwise duels among
11 candidates against the judge's published criteria (see BRIEF.md §E and
CANDIDATES.md): a clear feline grievance (ignored while the owner works),
one comic idea (mute to talk to me, unmute to ignore me), concrete
home-office detail (the mute button, the charger), and a punchline that
lands ("Twice." — a deliberate one-word sentence, the escalation beat).

Deterministic: stdlib only, no network, no randomness, no time. Every run
writes byte-identical output.
"""

import os
import sys

REVIEW = (
    "One star. He mutes himself to talk to me, then unmutes to ignore me. "
    "I have eaten his charger. Twice."
)


def main() -> int:
    text = REVIEW
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 130:
        print(f"gate fail: {len(text)} characters, need 1-130", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: only whitespace", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars, {len(text.split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
