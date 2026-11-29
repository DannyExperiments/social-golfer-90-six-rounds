"""Verify the schedule by the six group numbers assigned to each player."""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path


def verify(schedule):
    if len(schedule) != 6:
        raise ValueError("Expected six rounds")
    codes = [[] for _ in range(90)]
    for week in schedule:
        if len(week) != 10 or any(len(group) != 9 for group in week):
            raise ValueError("Expected ten groups of nine")
        assignment = [None] * 90
        for g, group in enumerate(week):
            for p in group:
                if type(p) is not int or not 0 <= p < 90 or assignment[p] is not None:
                    raise ValueError("Round contains an invalid or duplicate player")
                assignment[p] = g
        if None in assignment:
            raise ValueError("Missing player")
        for p, g in enumerate(assignment):
            codes[p].append(g)
    counts = Counter()
    partners = [0] * 90
    for p, q in combinations(range(90), 2):
        shared = sum(a == b for a, b in zip(codes[p], codes[q]))
        if shared > 1:
            raise ValueError(f"Players {p} and {q} meet in {shared} rounds")
        counts[shared] += 1
        partners[p] += shared
        partners[q] += shared
    if counts != {0: 1845, 1: 2160} or set(partners) != {48}:
        raise ValueError("Incorrect partner counts")
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schedule", type=Path)
    args = parser.parse_args()
    counts = verify(json.loads(args.schedule.read_text()))
    print(f"4005 player pairs: {counts[0]} never meet and {counts[1]} meet once.")
    print("All 90 players have exactly 48 distinct partners. PASS")
