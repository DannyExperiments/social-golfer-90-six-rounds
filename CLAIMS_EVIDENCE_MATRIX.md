# Claims and evidence

|Claim|Status|Evidence|
|---|---|---|
|Six rounds exist on 90 players in ten groups of nine with no repeated pair.|Proved, internally reviewed and Lean-verified|[Complete proof](proof/PROOF.md), [literal existential theorem](formalization/Schedule.lean)|
|The six rows of offsets expand to the sixty printed groups.|Computational, exactly replayable|[Reconstruction](verification/independent.py), [source comparison](verification/printed_schedule.py)|
|2,160 unordered pairs meet once, 1,845 never meet, every player meets 48 others.|Exact enumeration and counting|[Director replay](verification/director_check.py), [receipt](receipts/director.txt)|
|At most eleven rounds are possible.|Proved by the partner count|[Proof](proof/PROOF.md)|
|The witness improves the five-round entries of Miller–Valkov–Abel and the September atlas.|Documented comparison|[Prior art](audits/PRIORITY.md)|
|The largest feasible number of rounds and absolute historical priority.|Open or unestablished|[Scope](STATUS.md)|
