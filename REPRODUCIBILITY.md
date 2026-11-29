# Reproducibility

From the repository root, run the following commands with Python 3.9 or later. All four checks use only its standard library. The first checks every pair of groups across different rounds and rebuilds every group from the offsets. The second enumerates all within-group player pairs. The third checks the round assignments for all 4,005 possible pairs. The fourth compares the exact witness printed in TeX, formalized in Lean and embedded in the viewer.

~~~sh
python3 -IB verification/independent.py object/schedule.json --offsets object/offsets.txt
python3 -IB verification/pairs.py object/schedule.json 90 9 6
python3 -IB verification/director_check.py object/schedule.json
python3 -IB verification/printed_schedule.py
~~~

With the pinned toolchain, run the following command in the formalization directory. It elaborates the full six-round existence proof. The receipt lists the axioms. To reproduce the paper, see its [build instructions](paper/BUILD.md).

~~~sh
lean -DwarningAsError=true Schedule.lean
~~~

Verify all release files except the checksum file itself with the following command from the root.

~~~sh
shasum -a 256 -c SHA256SUMS.txt
~~~

[Formalization scope](formalization/README.md) · [Pair census](receipts/director.txt) · [Lean receipt](receipts/lean-axioms.txt)
