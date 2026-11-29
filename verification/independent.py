"""Independently check a social-golfer JSON schedule and optional cyclic offsets."""
import argparse
import json
from pathlib import Path


def verify(rounds, v, k, minimum):
    if v < 1 or k < 1 or v % k or minimum < 1:
        raise ValueError("parameters must be positive and k must divide v")
    if not isinstance(rounds, list) or len(rounds) < minimum:
        raise ValueError("too few rounds or invalid JSON structure")
    players = set(range(v))
    previous = []
    for r, row in enumerate(rounds, 1):
        if not isinstance(row, list) or len(row) != v // k:
            raise ValueError(f"round {r}: incorrect group count")
        blocks = []
        used = set()
        for g, group in enumerate(row, 1):
            if not isinstance(group, list) or len(group) != k:
                raise ValueError(f"round {r}, group {g}: incorrect size")
            if any(type(p) is not int for p in group):
                raise ValueError(f"round {r}, group {g}: non-integer player")
            block = set(group)
            if len(block) != k or block - players or used & block:
                raise ValueError(f"round {r}, group {g}: invalid or duplicate player")
            used.update(block)
            for old_r, old_g, old in previous:
                common = old & block
                if len(common) >= 2:
                    raise ValueError(
                        f"rounds/groups {old_r}/{old_g} and {r}/{g} "
                        f"repeat players {sorted(common)}"
                    )
            blocks.append((r, g, block))
        if used != players:
            raise ValueError(f"round {r}: incomplete partition")
        previous.extend(blocks)
    return len(previous) * k * (k - 1) // 2


def check_offsets(rounds, path, v, k):
    rows = [[int(x) for x in line.split()]
            for line in path.read_text().splitlines() if line.strip()]
    if not rows or rows[0] != [0] or len(rows) != 1 + len(rounds):
        raise ValueError("offset header or round count mismatch")
    n = v // k
    for r, (row, groups) in enumerate(zip(rows[1:], rounds), 1):
        if (len(row) != n or row.count(-1) != 1 or
                any(a < -1 or a >= k for a in row)):
            raise ValueError(f"round {r}: malformed offsets")
        i = row.index(-1)
        rebuilt = [tuple(range(i * k, (i + 1) * k))]
        for t in range(k):
            rebuilt.append(tuple(j * k + (a + t) % k
                                 for j, a in enumerate(row) if a != -1))
        if sorted(rebuilt) != sorted(tuple(sorted(group)) for group in groups):
            raise ValueError(f"round {r}: reconstruction differs")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schedule", type=Path)
    parser.add_argument("v", nargs="?", type=int, default=90)
    parser.add_argument("k", nargs="?", type=int, default=9)
    parser.add_argument("minimum", nargs="?", type=int, default=6)
    parser.add_argument("--offsets", type=Path)
    args = parser.parse_args()
    try:
        schedule = json.loads(args.schedule.read_text())
        count = verify(schedule, args.v, args.k, args.minimum)
        if args.offsets:
            check_offsets(schedule, args.offsets, args.v, args.k)
    except (ValueError, OSError) as error:
        parser.exit(1, f"FAIL: {error}\n")
    print(f"PASS: {len(schedule)} rounds; {count} distinct unordered pairs")
    if args.offsets:
        print("All offset rows reconstruct the corresponding partition.")
