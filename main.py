"""One-Star Earth: An Alien's Verdict.

Writes a single two-sentence one-star review of planet Earth, as filed by a
disappointed alien tourist, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: the same text on every run.
"""

import os
import re

ENTRY_TEXT = (
    "One star. The listing promised breathable air and complimentary gravity, "
    "but the air tasted of exhaust, the gravity threw my luggage down three "
    "flights of stairs, and the locals just smiled and called it character "
    "\u2014 would not rebook."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 250, f"entry must be 1-250 chars, got {len(text)}"
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text) if s]
    assert len(sentences) <= 2, f"entry must be at most two sentences, got {len(sentences)}"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
