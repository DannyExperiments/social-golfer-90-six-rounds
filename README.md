# Six rounds for ninety social golfers in ten groups of nine

[![Repository verification](https://github.com/DannyExperiments/social-golfer-90-six-rounds/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/social-golfer-90-six-rounds/actions/workflows/verify.yml)
[![Exact schedule replay](https://github.com/DannyExperiments/social-golfer-90-six-rounds/actions/workflows/diagnostics.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/social-golfer-90-six-rounds/actions/workflows/diagnostics.yml)
[![Lean verification](https://github.com/DannyExperiments/social-golfer-90-six-rounds/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/social-golfer-90-six-rounds/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/social-golfer-90-six-rounds/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/social-golfer-90-six-rounds/actions/workflows/pdf.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24642243.svg)](https://doi.org/10.5281/zenodo.24642243)

**Ninety people can play six rounds in ten groups of nine, and no pair plays together twice.** Each golfer meets 48 different partners. Miller, Valkov and Abel list five rounds for this parameter pair. The six-round construction raises that lower bound by one. Counting possible partners gives an upper bound of eleven. [Paper and printable schedule](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Complete proof](proof/PROOF.md) · [Schedule JSON](object/schedule.json) · [Published comparison, Table 5](https://doi.org/10.3390/sym18020269)

## Explore the proof in 3D

![Rotating model showing the first and second rounds' selected groups meeting only at player 81.](figures/guide.gif)

Each ring contains nine players. Round one’s teal group and round two’s orange group both contain player 81. The two groups meet in just one column because the required offset difference occurs only once. Choose different rounds and groups, rotate the rings, and inspect the two rosters in the [offline viewer](figures/explore.html). To use it locally, download and open the HTML file. The GIF plays directly in this README. [Illustrated guide](figures/README.md)

## How six rows encode the schedule

Write the players as ten columns of nine. Each round uses a different full column as one group. The other nine groups each take one player from each remaining column. Moving one step around every included ring produces the next group. If two groups from different rounds shared two players, the same offset difference would have to occur in two of their common columns. All fifteen pairs of rounds have eight distinct differences in their eight common columns. [Offsets](object/offsets.txt) · [Intersection proof](proof/PROOF.md)

## Verification and scope

The director replay classifies every unordered player pair across the six rounds. Of the 4,005 pairs, 2,160 meet once and 1,845 never meet. A separate check reads the literal schedule in Lean and proves the six-round existence theorem with its partition and pair conditions. The largest feasible round count remains open on this evidence. Internally reviewed, not peer reviewed. [Run the checks](REPRODUCIBILITY.md) · [Lean theorem](formalization/Schedule.lean) · [Literature audit](audits/PRIORITY.md) · [AI disclosure](AI_DISCLOSURE.md)
