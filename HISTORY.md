# Version history

## Repository release v1.2.0 · 22 December 2026

The [row bound](lean/CirculantEntropy/ProbeRows.lean) explains why linearly many bits require at least a constant times the length divided by its logarithm in rows. For each nonzero binary row, [BlockCount](lean/CirculantEntropy/BlockCount.lean) counts the first rows that annihilate a block of consecutive columns. The union bound over 22 blocks gives a failure probability strictly below $1/1000$. [Corollary 7.1](paper/sections/07-toeplitz.tex) now gives an explicit finite lower bound for exact online convolution. For lengths of at least $2^{64}$, one fixed vector works at every positive word size. The [formal model](lean/CirculantEntropy/ProbePlan.lean) includes repeated probes. The [expectation argument](lean/CirculantEntropy/ProbeRandom.lean) applies to input-independent random tapes with zero error.

The independent statement list grows from 22 to 25 and the axiom inventory from 453 to 504. The [theorem map](docs/theorem-map.md) identifies the remaining differences between the paper and the formal proof.

## Repository release v1.1.0 · 20 December 2026

[Source comparison](lean/CirculantEntropy/SourceComparison.lean) proves the implication from the catalogue problem to the eventual real-matrix statement with strictly fewer rows than columns. It includes the two input entropies, the reindexing in equation (1.1), both Toeplitz constants and the exact width at powers of two. The [online construction](lean/CirculantEntropy/Online.lean) realizes all separated blocks in one vector. [TwoBits](lean/CirculantEntropy/TwoBits.lean) checks both exact values for two bits.

The paper now spells out the conditioning, exceptional frequencies and the decoding and counting arguments. The [independent comparison](lean/comparator.json) expands from 3 statements to 22. Axiom checks and replay cover 453 declarations. The [finite tests](computations/README.md) include constant comparisons and the vector indexing at two scales.

## Repository release v1.0.1 · 18 December 2026

Specify the cyclic indexing and the meaning of repeated output rows. Distinguish the conditional entropy bound from the existence of a fixed Toeplitz matrix. The manuscript and proof sources are unchanged from the 18 December layout update.

## Typesetting update · 18 December 2026

- The 12-page PDF leaves at least one inch of clear space on each side, including above the running title and below the page number. The abstract, notes, running heads and references use 10-point type.
- Added a [page margin check](scripts/check_pdf.py) and refreshed the [verification record](verification/README.md) and source archive digest.
- The manuscript date, mathematical text, numbering, Lean sources and licenses are unchanged.

## 1.0.0 · 15 December 2026

First repository edition of *Entropy of partial circulant products and binary Toeplitz matrices*.

- Added the manuscript, section sources, bibliography and PDF.
- Reorganized the [earlier formalization](https://github.com/yxchen-leo/open-math-agents/tree/f0a8800c243a1bc236d7a6d1bc4bce30c9a48bf0/research/mo-176987) for Lean 4.35.0 with pinned Mathlib dependencies.
- Separated three independently stated proof obligations from their solutions and mapped 23 audited declarations to the paper.
- Included exact finite checks, an export comparison and kernel replay, a reproducible source archive builder and a GitHub workflow.

The [Left to Solve submission](https://github.com/lefttosolve2/open-math-agents/pull/294562) concerns the earlier platform statement. This repository has its own scope as described in the [theorem map](docs/theorem-map.md).
