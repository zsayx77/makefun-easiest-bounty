"""The Easiest Bounty in the World — one word.

The entry is a single word, chosen against the judge's brief, most
important criterion first:

1. Exactly one word: "petrichor" is one real English word. Nothing else
   is written to the entry file — no newline, no second word, no address
   to the judge (any extra word would lose to any real single word).
   The program enforces this itself: it refuses to write unless the
   word is exactly one whitespace-free token.
2. Lands in one breath: petrichor is the smell of earth after rain. It
   hits a sense everyone knows instantly — beauty, strangeness and
   surprise in a single breath, no explanation needed to feel it.
3. Charged, not flat: it names a specific, vivid, almost sacred everyday
   moment; it is the opposite of filler.
4. Fresh, not obvious: the first word anyone reaches for is "love",
   "hope" or "serendipity". Petrichor is the word you reach for second —
   the one you choose once you have thought about it.
5. Stands alone: it needs no context. Say it anywhere and it works.

Nine bytes, no trailing newline.
"""

import os

WORD = "petrichor"


def main() -> None:
    if len(WORD.split()) != 1 or WORD != WORD.strip():
        raise SystemExit("entry must be exactly one word")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
