#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse.

A deterministic excuse composer: it scores a small pool of original
boss-text candidates on relatability, specificity, twist placement and
word budget, penalises tired cliches, and prints exactly one message
(under 25 words) by default.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass

WORD_LIMIT = 25  # every message must stay strictly under this

# Lanes the field will be full of; a candidate leaning on one is buried.
CLICHES = ("traffic", "hostage", "resigned", "time zone", "snooze button")


@dataclass(frozen=True)
class Candidate:
    text: str
    relatability: int  # 0-10: has everyone lived this exact morning?
    specificity: int   # 0-10: concrete details over vague claims
    twist: int         # 0-10: does the last phrase reframe the setup?


CANDIDATES = [
    # Winner's lane: the false morning. Everyone has dreamed the whole
    # routine — shower, commute, standup — and woken up having done
    # none of it. The list escalates, then the last clause quietly
    # blames the boss's dream-self for approving the day off, so the
    # twist lands on the final words instead of trailing off.
    Candidate(
        "Coming now, sorry — two hours late because I dreamed I'd "
        "showered, commuted, nailed standup, and you'd approved my day off.",
        relatability=10, specificity=10, twist=10,
    ),
    Candidate(
        "Sorry, two hours late — I dreamed the whole commute, badge tap "
        "and all, then opened my eyes at home. Heading in now.",
        relatability=9, specificity=8, twist=7,
    ),
    Candidate(
        "Sorry, two hours late — my alarm went off inside my dream, so "
        "dream-me hit snooze and rolled over. On my way now.",
        relatability=9, specificity=7, twist=7,
    ),
    Candidate(
        "Two hours late, sorry — I answered your emails in my sleep and "
        "genuinely thought I'd already started. Heading in now.",
        relatability=8, specificity=7, twist=6,
    ),
    Candidate(
        "Sorry I'm two hours late; my body installed an overnight update "
        "and rebooted straight past the alarm. Coming now.",
        relatability=6, specificity=6, twist=7,
    ),
    Candidate(
        "Two hours late, sorry — traffic was awful and my alarm never "
        "went off, but I'm on my way now.",
        relatability=5, specificity=2, twist=1,
    ),
]


def word_count(text: str) -> int:
    return len(text.replace("—", " ").split())


def score(candidate: Candidate) -> float:
    words = word_count(candidate.text)
    if words >= WORD_LIMIT:
        return float("-inf")
    total = (
        candidate.relatability * 3.0
        + candidate.specificity * 2.5
        + candidate.twist * 3.0
    )
    # A boss text must own the lateness and promise movement.
    lowered = candidate.text.lower()
    if "two hours late" in lowered:
        total += 4.0
    if "coming now" in lowered or "on my way" in lowered or "heading in" in lowered:
        total += 4.0
    # Brevity is punch: reward lines that land well inside the budget.
    total += max(0, 22 - words) * 0.4
    # The surprising phrase belongs last. A line that spends its twist
    # early and ends on logistics ("...on my way now") leaks the laugh,
    # so endings that reframe the setup earn a bonus.
    final_clause = lowered.rsplit(",", 1)[-1]
    if any(marker in final_clause
           for marker in ("day off", "at home", "reality", "already started")):
        total += 5.0
    for cliche in CLICHES:
        if cliche in lowered:
            total -= 12.0
    return round(total, 2)


def ranked() -> list[tuple[float, Candidate]]:
    # Deterministic: score first, then shorter line, then pool order.
    indexed = [(score(c), word_count(c.text), i, c)
               for i, c in enumerate(CANDIDATES)]
    indexed.sort(key=lambda item: (-item[0], item[1], item[2]))
    return [(value, candidate) for value, _words, _i, candidate in indexed]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--explain", action="store_true",
                        help="show the scoring behind the chosen message")
    parser.add_argument("--candidates", action="store_true",
                        help="list every candidate, best first")
    args = parser.parse_args()

    results = ranked()
    best_score, best = results[0]

    if args.candidates:
        for value, candidate in results:
            print(f"[{value:5.1f}] ({word_count(candidate.text)} words) "
                  f"{candidate.text}")
        return
    if args.explain:
        print(best.text)
        print(f"words: {word_count(best.text)} (limit: under {WORD_LIMIT})")
        print(f"relatability: {best.relatability}/10  "
              f"specificity: {best.specificity}/10  twist: {best.twist}/10")
        print(f"score: {best_score} "
              f"(runner-up: {results[1][0]}, margin: "
              f"{round(best_score - results[1][0], 2)})")
        assert all(word_count(c.text) < WORD_LIMIT for c in CANDIDATES)
        return
    print(best.text)


if __name__ == "__main__":
    main()
