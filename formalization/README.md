# Lean scope

The public theorem `SocialGolfer.six_rounds_exist` proves the existence of a schedule satisfying the exact six-round social-golfer conditions on ninety players. The explicit list `witness` is transcribed from the schedule JSON. Its validity is proved in `SocialGolfer.witness_valid`.

The predicate `Valid` requires six round slots, ten groups per round and nine entries per group. Concatenating the ten groups must give a permutation of the list of natural numbers from 0 through 89. Consequently each player appears exactly once per round, with no duplicates or out-of-range identifiers.

The final clause uses `List.Pairwise` across the round slots. For each pair of slots in schedule order, every group of the earlier round shares at most one member with every group of the later round. A repeated meeting of players p and q would put both players into the intersection of two such groups. Conversely an intersection of size at least two would repeat a pair, since all entries in each group are distinct. This clause tests repeated round slots too, even if their lists happen to agree.

The formal proof counts each in-range player and checks the player-identifier bounds, derives that the round list is a permutation, and checks all group intersections. Lean's kernel verifies the result using its standard library. No external solver, native decision oracle, custom axiom or proof placeholder is used. The existential theorem establishes six as a lower bound. Optimality and bibliographic priority are outside its scope.

The source and toolchain file suffice for replay with `lean -DwarningAsError=true Schedule.lean`. The axiom report names only standard Lean axioms. The separate negative test duplicates a whole round, preserving all partition and shape checks while breaking pairwise compatibility.
