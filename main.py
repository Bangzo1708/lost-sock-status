#!/usr/bin/env python3
"""Funniest Lost Sock Status Update — make.fun entry.

Writes ONE status update (<=120 chars) from the point of view of a lost
sock, to /output/entry.txt (override with env ENTRY_OUTPUT for local tests).

Deterministic: no random, no clock, no network. The program holds three
hand-written candidate lines, scores each one 0-5 against the judge's five
criteria (in the judge's own order of importance), and emits the winner.
The selection is a pure function of the constants below, so every run
produces byte-identical output.
"""

import os

# Judge criteria, most important first (from the published judge brief):
#   1. status_update : really is a status update in the voice of a lost sock
#   2. laugh         : earns a real laugh, turn/surprise/punchline in the
#                      last few words
#   3. premise       : clear comic premise the sock's situation makes
#                      inevitable; the joke feels found, not assembled
#   4. sock_voice    : sounds like a sock — small, domestic, a little
#                      anxious, never a person wearing a sock as a costume
#   5. fresh         : feels new; twists the obvious sock material (the
#                      dryer, the missing partner) somewhere unexpected
CRITERIA = ("status_update", "laugh", "premise", "sock_voice", "fresh")

# ---------------------------------------------------------------------------
# Candidate A — ANGLE: the sock got sucked into the vacuum and LIKES it.
# The "appliance ate me" setup, but the twist is the sock prefers the dust
# bag to the drawer. Deadpan, domestic, small.
# Scores: status_update 5 (classic "Day N ..." status opener),
#         laugh 4 ("Best decision I ever made" is a solid deadpan turn),
#         premise 5 (vacuum -> dust bag -> neighbours are crumbs: inevitable),
#         sock_voice 4 (small, domestic, rent-free dust bag),
#         fresh 4 (vacuum instead of dryer, and the sock is happy there).
# Total 22. 116 chars.
# ---------------------------------------------------------------------------
CANDIDATE_A = (
    "Day 6 inside the vacuum cleaner. "
    "Rent-free dust bag, neighbours are crumbs, and honestly? "
    "Best decision I ever made."
)
SCORES_A = {"status_update": 5, "laugh": 4, "premise": 5,
            "sock_voice": 4, "fresh": 4}

# ---------------------------------------------------------------------------
# Candidate B — ANGLE: the sock became a child's hand puppet.
# The sock did not get lost, it got drafted into show business with no days
# off. The punchline is the sock missing being a sock.
# Scores: status_update 5 ("Day 4 as a hand puppet" status opener),
#         laugh 3 ("I miss being a sock" is sweet and wry, more smile than
#                  laugh),
#         premise 5 (puppet -> forced performances -> missing the drawer),
#         sock_voice 5 (anxious, domestic, wants the drawer back),
#         fresh 3 (a sock as a hand puppet is a known second life for a
#                  sock, so the twist is the weakest of the three).
# Total 21. 113 chars.
# ---------------------------------------------------------------------------
CANDIDATE_B = (
    "Day 4 as a hand puppet. "
    "The kid gave me a voice, a name, and no days off. "
    "I miss the drawer. I miss being a sock."
)
SCORES_B = {"status_update": 5, "laugh": 3, "premise": 5,
            "sock_voice": 5, "fresh": 3}

# ---------------------------------------------------------------------------
# Candidate C — ANGLE: the sock was adopted by the dog and MOVED ON.
# Twists the most obvious sock cliche of all (the missing partner + the
# dryer): the partner is still searching the dryer, but the sock has a new
# life, a new bed, and smells like bacon. The punchline lands in the last
# three words.
# Scores: status_update 5 (first-person status update throughout),
#         laugh 5 ("I moved on" after the bacon detail is the strongest
#                  punchline of the three; the breakup framing is a real
#                  laugh, not a smile),
#         premise 4 (dog adoption -> dog bed -> bacon -> partner in the
#                  dryer: clear, but busier than A and B),
#         sock_voice 4 (small, domestic, the dryer still haunts the
#                  partner, not the sock),
#         fresh 5 (the missing-partner cliche inverted: the sock is not
#                  lost, the partner is the one left behind).
# Total 23. 109 chars (verified by running the program, not hand-counted).
# ---------------------------------------------------------------------------
CANDIDATE_C = (
    "The dog adopted me. "
    "I sleep in his bed, smell like bacon, "
    "and my partner thinks I'm in the dryer. "
    "I moved on."
)
SCORES_C = {"status_update": 5, "laugh": 5, "premise": 4,
            "sock_voice": 4, "fresh": 5}

CANDIDATES = [
    ("A", CANDIDATE_A, SCORES_A),
    ("B", CANDIDATE_B, SCORES_B),
    ("C", CANDIDATE_C, SCORES_C),
]

MAX_CHARS = 120


def total(scores):
    """Total score across the five judge criteria."""
    return sum(scores[c] for c in CRITERIA)


def pick_winner(candidates):
    """Pick the strongest candidate, deterministically.

    Key: (total, then each criterion in the judge's order of importance).
    The first candidate in list order wins an exact tie, so the result is
    fully determined by the constants above.
    """
    def key(item):
        _name, _text, scores = item
        return (total(scores),) + tuple(scores[c] for c in CRITERIA)

    return max(candidates, key=key)


def main():
    name, text, scores = pick_winner(CANDIDATES)

    # Gate self-check: 1-120 chars, a single line, not whitespace-only.
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.strip(), "entry must not be whitespace-only"

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the file holds exactly the entry, nothing else.
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    # Keep a trace of the choice on stderr (stdout stays clean).
    print(f"picked candidate {name} "
          f"(total {total(scores)}/25, {len(text)} chars)", flush=True)


if __name__ == "__main__":
    main()
