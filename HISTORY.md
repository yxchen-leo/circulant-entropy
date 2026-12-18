# Version history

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
