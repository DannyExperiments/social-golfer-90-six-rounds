# Mathematical verification

The ten groups in each round are a partition because each included column contributes a cyclic translate for each of its nine positions, while the omitted column forms its own complete group. Across two rounds, full-column groups are disjoint and each translated group meets any column at most once. For two translated groups, a shared player fixes the value of the offset difference modulo nine. Direct subtraction in the eight common columns gives eight distinct residues in all fifteen cases.

Independent code assigns each player its six group indices. Comparing those vectors confirms that exactly 2,160 pairs meet once and 1,845 never meet. Swapping two players within the last round preserved its partition while creating a repeated meeting between players 3 and 65; the director verifier rejected the mutation. A separate Lean negative control duplicated a whole round and the compatibility proof failed. [Original schedule](../object/schedule.json) · [Director receipt](../receipts/director.txt) · [Kernel replay](../receipts/lean-fresh.txt)

The 60 group lists in the printed schedule, all 15 missing residues, and the Lean witness were compared to the JSON and offsets. Existence at six rounds is certified. Neither finite checking nor the formal existence statement settles optimality.
