# Paper and Lean correspondence

[Manuscript](../output/pdf/CirculantEntropy.pdf) · [Statement file](../lean/Challenge.lean) · [Machine-readable list](../formalization.yaml)

The interface has three theorems. They state the mathematical claims using definitions independent of the proof modules. The two environments are loaded separately by the comparator. The remaining rows index proof steps and related formulations by mathematical role.

## Interface

| Paper | Declaration | File |
| --- | --- | --- |
| Theorem 1.1, both row thresholds and both conditionings | `CirculantClaim.conditional_bound` | [Solution.lean](../lean/Solution.lean) |
| Theorem 1.2, existence and both lower bounds | `CirculantClaim.matrix_exists` | [Solution.lean](../lean/Solution.lean) |
| Theorem 1.2, random first row | `CirculantClaim.matrix_average` | [Solution.lean](../lean/Solution.lean) |

## Supporting declarations

| Paper | Declaration | File |
| --- | --- | --- |
| MathOverflow 176987, original unconditional bound | `OMA.solution` | [Entropy.lean](../lean/CirculantEntropy/Entropy.lean) |
| Unconditional entropy for n at least two | `entropy_all_n` | [Entropy.lean](../lean/CirculantEntropy/Entropy.lean) |
| Section 4, invariant Gaussian mass bound | `SmallMass.reverse` | [Gaussian.lean](../lean/CirculantEntropy/Gaussian.lean) |
| Section 5, count of ideals | `CountIdeals.bound` | [Ideals.lean](../lean/CirculantEntropy/Ideals.lean) |
| Section 5, exceptional frequencies | `Negacyclic.Frame.exceptional` | [Exceptional.lean](../lean/CirculantEntropy/Exceptional.lean) |
| Section 6, collision control | `Osc.pair_bound` | [Fourier.lean](../lean/CirculantEntropy/Fourier.lean) |
| Theorem 1.1, threshold s0 | `Circulant.Conditional.all_n` | [ConditionalEntropy.lean](../lean/CirculantEntropy/ConditionalEntropy.lean) |
| Equation (1.4), collision estimate | `Circulant.Conditional.fewer_collisions` | [ConditionalEntropy.lean](../lean/CirculantEntropy/ConditionalEntropy.lean) |
| Theorem 1.1, threshold s1 for log n greater than 250 | `Circulant.Conditional.fewer_rows` | [ConditionalEntropy.lean](../lean/CirculantEntropy/ConditionalEntropy.lean) |
| Theorem 1.1, exchange of conditioning variables | `Circulant.Conditional.interchange` | [ConditionalEntropy.lean](../lean/CirculantEntropy/ConditionalEntropy.lean) |
| Partial rows, exact cutoff | `Circulant.Conditional.cutoff` | [PartialRows.lean](../lean/CirculantEntropy/PartialRows.lean) |
| Partial rows, original size range | `Circulant.Conditional.source` | [PartialRows.lean](../lean/CirculantEntropy/PartialRows.lean) |
| Entropy unchanged by the real embedding | `Circulant.Conditional.real_agrees` | [RealProduct.lean](../lean/CirculantEntropy/RealProduct.lean) |
| Real matrix interpretation | `Circulant.Conditional.real_bound` | [RealProduct.lean](../lean/CirculantEntropy/RealProduct.lean) |
| Theorem 1.2, average bound | `BinaryToeplitz.average` | [Toeplitz.lean](../lean/CirculantEntropy/Toeplitz.lean) |
| Section 7, fixing the first row | `BinaryToeplitz.fixed_row` | [Toeplitz.lean](../lean/CirculantEntropy/Toeplitz.lean) |
| Conjecture 1 of Clifford, Jalsenius and Sach | `BinaryToeplitz.conjecture_one` | [Toeplitz.lean](../lean/CirculantEntropy/Toeplitz.lean) |
| Section 7, all admissible heights | `BinaryToeplitz.all_heights` | [Toeplitz.lean](../lean/CirculantEntropy/Toeplitz.lean) |
| Theorem 1.1, both size ranges | `EntropyPaper.correlations` | [EntropyTheorems.lean](../lean/CirculantEntropy/EntropyTheorems.lean) |
| Theorem 1.2, chosen matrix and both bounds | `EntropyPaper.toeplitz` | [EntropyTheorems.lean](../lean/CirculantEntropy/EntropyTheorems.lean) |

## Scope outside Lean

- **Corollary 7.1** — Paper proof for zero-error online computation under the stated memory assumptions.
- **Section 8, small example** — Exact finite enumeration in [computations/finite.py](../computations/finite.py).

Conditioning means an average over the known string. The row count uses natural logarithms, while entropy and the Toeplitz width use binary logarithms. Widths are rounded down. Products are integer-valued. Lean also checks real-valued products. The proof of Corollary 7.1 about the computational model is outside Lean.

[Proof outline](proof-outline.md) · [Public source history](contributions.md) · [Reproduce the checks](reproducibility.md)
