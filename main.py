"""One Line: The Fridge at Midnight — make.fun entry.

Writes one sentence (at most 280 characters) to /output/entry.txt.
Deterministic, standard library only, no network.

Judge brief, in order: funniest line about that exact scene; a surprise
twist as the engine; clean setup/payoff with no wasted words; true to
the late-night fridge run; avoid the stock moves (the sad light, the
snack raid, the diet vow) or turn them into something new.
"""

import os

# Candidates drafted against the brief, then cut down. The winner drops
# every stock move and reframes the midnight stare-down as an excavation:
# the reader expects a snack, gets archaeology, and the finds escalate
# from expired yogurt to mystery sauces to a lemon with a past. Revised
# once to add the socks: one true, recognisable detail that grounds the
# absurd frame in the real 12 a.m. kitchen shuffle.
CANDIDATES = [
    "At midnight I open the fridge like a detective revisiting the crime scene, and the cheese, my only witness, has already lawyered up.",
    "Opening the fridge at midnight in my socks turns me into an archaeologist of my own bad decisions, excavating one expired yogurt, three mystery sauces, and a lemon with a past.",
    "I open the fridge at midnight not to eat, just to confirm the leftovers are still in a committed relationship with the back shelf.",
    "At midnight, opening the fridge is a tiny press conference where every leftover refuses to comment and the pickles demand a lawyer.",
    "Opening the fridge at midnight is speed-running a breakup: I stare, the hummus stares back, and we both agree this is not working.",
    "At midnight I open the fridge hoping for a snack and find a family meeting I was not invited to, chaired by an expired yogurt.",
]


def pick() -> str:
    """Deterministically pick the candidate that best fits the brief.

    Every candidate must pass the gate (1-280 chars, one sentence-ish
    line, not blank). The winner is the one carrying all four fresh
    markers: the exact midnight scene, the archaeology twist, the
    escalating finds, and the deadpan final image. Ties break toward
    the shorter line, which also helps the size tie-break.
    """
    markers = ("midnight", "archaeologist", "mystery sauces", "lemon with a past")
    valid = [c for c in CANDIDATES if 1 <= len(c) <= 280 and c.strip()]
    scored = [(sum(m in c for m in markers), -len(c), c) for c in valid]
    return max(scored)[2]


ENTRY = pick()


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
