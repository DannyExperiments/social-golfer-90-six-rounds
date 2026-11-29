"""Compare the 60 typeset groups, cyclic certificate, and Lean witness with the JSON."""
import json
from ast import literal_eval
from itertools import combinations
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
schedule = json.loads((ROOT / "object/schedule.json").read_text())
tex = (ROOT / "paper/main.tex").read_text()
blocks = re.findall(r"\\texttt\{([0-9 ]+)\}", tex)
groups = [list(map(int, row.split())) for row in blocks]
expected = []
for r in range(0, 6, 2):
    for group in range(10):
        expected.extend([schedule[r][group], schedule[r+1][group]])
if groups != expected:
    raise ValueError("Printed groups differ from schedule.json")
offsets = [list(map(int, s.split())) for s in (ROOT/"object/offsets.txt").read_text().splitlines()[1:]]
rows = re.findall(r"(?m)^[1-6] &(.*?)\\\\", tex)
if [[-1 if cell.strip() == "--" else int(cell) for cell in row.split("&")] for row in rows] != offsets:
    raise ValueError("Offsets in the paper and certificate differ")
missing = []
for a,b in combinations(offsets,2):
    values={(x-y)%9 for x,y in zip(a,b) if x>=0 and y>=0}
    rest=set(range(9))-values
    if len(rest)!=1:
        raise ValueError("Two rows have a repeated difference")
    missing.append(rest.pop())
match = re.search(r"single missing residues are\s*\\\[(.*?)\\\]", tex, re.S)
if not match or [int(k) for k in re.findall(r"\d+",match.group(1))] != missing:
    raise ValueError("Printed missing residues disagree with offsets")
lean = (ROOT/"formalization/Schedule.lean").read_text()
literal = re.search(r"def witness : Schedule := (\[.*?^\])", lean, re.M|re.S)
if not literal or literal_eval(literal.group(1)) != schedule:
    raise ValueError("Lean witness differs from JSON")
viewer = (ROOT/"figures/explore.html").read_text()
visual = re.search(r"const schedule=(\[.*?\]), q=id",viewer)
if not visual or json.loads(visual.group(1))!=schedule:
    raise ValueError("Viewer witness differs from JSON")
print("60 printed groups, 60 offsets, 15 missing residues, Lean and viewer agree. PASS")
