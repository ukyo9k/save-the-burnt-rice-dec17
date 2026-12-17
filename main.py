#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Drafting notes (original work, written for this bounty):

Judge criteria: practical right away, keep texture (not mushy),
cut burnt smell, keep charred bits out. Gate: 1-280 chars.

Round 1 candidates (all over budget, 292-366 chars) established the
technique order but were too wordy:
  A. Off-heat/no-stir, spoon top layer leaving bottom inch, bread +
     damp towel 10 min, fork-fluff, no rinsing. (346 - too long)
  B. Vent smoke, pale top into clean bowl with buffer layer, bread
     under damp towel, no added water. (292 - still over)
  C/D. Same beats with more explanation of why char spreads and why
     rinsing ruins grains. (366/339 - explanation ate the budget)

Round 2 compressed to telegram style, keeping every scored beat:
  E. 288 - close; 'grains stay separate' texture payoff worth keeping.
  F. 279 - fits, but 'serve unrinsed' states texture weakly.
  G. 276 - fits; 'cover rice with bread' slightly ambiguous.
  H. 275 - clear, but no explicit texture payoff.
  I/J. 283/282 - best wording, a few chars over.
  Final: trimmed I/J ('now', articles) to 277 chars (+ newline = 278),
  keeping: immediate off-heat + venting, never stir/scrape (char
  stays put), pale top only into a clean wide bowl with a buffer
  layer sacrificed above the scorched bottom (no charred bits),
  bread slice under a damp towel for 10 minutes (absorbs burnt
  smell), discard bread, fork-fluff, and explicitly no rinsing so
  grains stay separate instead of turning mushy.
"""

import os

ENTRY = (
    "1. Off heat, lid off to vent smoke; never stir or scrape.\n"
    "2. Spoon pale top rice into clean wide bowl, leaving scorched "
    "bottom plus buffer layer behind.\n"
    "3. Bread on top under a damp towel, 10 min to absorb smell; "
    "discard bread, fluff with fork. No rinsing—grains stay separate.\n"
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
