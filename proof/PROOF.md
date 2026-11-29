# Six rounds for ninety players

Let W(g,k) be the greatest number of rounds with g disjoint groups of size k per round in which each unordered player pair meets at most once. For ten groups of nine, the following explicit witness proves 6 ≤ W(10,9) ≤ 11. The complete roster of all sixty groups is printed on page 2. [Paper](../paper/main.pdf) · [Schedule](../object/schedule.json)

Number the players 9j+x, where 0 ≤ j ≤ 9 and x is represented by a residue from 0 through 8. In each of the following rows the dash selects a full column for one group. For each shift t=0,…,8, take the player 9j+((aⱼ+t) mod 9) in each of the other columns. These nine players form one translated group.

~~~text
round    0 1 2 3 4 5 6 7 8 9
  1      – 0 0 0 0 0 0 0 0 0
  2      0 – 1 2 3 4 5 6 7 8
  3      5 0 – 1 5 2 8 6 4 3
  4      2 0 7 – 8 4 6 1 5 2
  5      1 0 8 4 6 – 1 3 2 7
  6      3 0 3 2 7 1 4 – 8 6
~~~

In every included column the nine shifts run through the nine players exactly once. Adding the full dashed column completes the partition. The full columns of different rounds are disjoint. Any translated group contains at most one player from any specified column.

It remains to compare translated groups from distinct rows a,b. A player can belong to both groups in column j only if aⱼ−bⱼ = u−t modulo 9, where t,u are their respective shifts. Both groups use eight common columns. Reducing the eight differences modulo nine gives each residue once except for the missing value in this table. Each entry is computed from the earlier round minus the later.

|Round|2|3|4|5|6|
|---|---|---|---|---|---|
|1|0|2|6|4|4|
|2| |8|1|0|4|
|3| | |4|1|3|
|4| | | |6|7|
|5| | | | |4|

For instance, rounds 1 and 2 give differences 8,7,6,5,4,3,2,1 in columns 2 through 9. Taking t=0, u=1 produces exactly one common player, number 81. Every pair of translated groups shares at most one player by the corresponding difference calculation. This completes the existence proof.

A player meets eight new partners in every round and has 89 possible partners, so there are at most ⌊89/8⌋ = 11 rounds. Earlier comparison tables supply five. The construction raises the lower bound to six and leaves the exact optimum undecided. [Prior art](../audits/PRIORITY.md)
