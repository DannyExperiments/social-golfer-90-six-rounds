"""Verify a social golfer schedule using every pair. No dependencies."""
import json
import sys
from itertools import combinations
from pathlib import Path

def verify(weeks, players, size):
    if type(weeks) is not list or not weeks or players % size:
        raise ValueError("invalid schedule or parameters")
    seen = set()
    for week, blocks in enumerate(weeks, 1):
        if len(blocks) != players // size or any(len(b) != size for b in blocks):
            raise ValueError(f"round {week} has wrong group sizes")
        roster = [x for b in blocks for x in b]
        if any(type(x) is not int for x in roster) or sorted(roster) != list(range(players)):
            raise ValueError(f"round {week} is not a partition")
        for block in blocks:
            for pair in combinations(sorted(block), 2):
                if pair in seen:
                    raise ValueError(f"repeated pair {pair} in round {week}")
                seen.add(pair)
    return len(weeks), len(seen)

if __name__ == "__main__":
    schedule = json.loads(Path(sys.argv[1]).read_text())
    if isinstance(schedule, dict):
        schedule = schedule['weeks']
    w,pairs = verify(schedule, int(sys.argv[2]), int(sys.argv[3]))
    if w < int(sys.argv[4]): raise ValueError("too few rounds")
    print(f"{w} rounds, {pairs} distinct pairs")
