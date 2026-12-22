# Proof outline

## Correlations and collisions

[Section 1](../paper/sections/01-correlations.tex) conditions on one string and compares two independent copies of the other. By Jensen's inequality the conditional entropy is at least the negative binary logarithm of the averaged collision probability. Reflection exchanges the two conditioning variables. Appending rows preserves the lower bound.

## Three ranges

[Section 2](../paper/sections/02-finite-ranges.tex) handles $\log n\le99$ by binary projection and the next range up to 250 by Fourier averaging modulo sixteen. For larger $n$, [Section 3](../paper/sections/03-projection.tex) groups the correlations using a signed cyclic shift. Fourier inversion reduces the estimate to controlling frequencies at which a lattice has large Gaussian mass.

[Section 4](../paper/sections/04-gaussian-mass.tex) extracts an invariant subspace of small covolume. [Section 5](../paper/sections/05-exceptional-frequencies.tex) relates the invariant subspaces to lines over a cyclotomic field and bounds the exceptional volume by counting denominator ideals. [Section 6](../paper/sections/06-entropy-bound.tex) combines the exceptional and regular estimates.

## The Toeplitz application

[Section 7](../paper/sections/07-toeplitz.tex) partitions the rows into fifteen blocks of equal length. Conditional subadditivity and cyclic symmetry give a lower bound on average over first rows. Fixing a suitable first row produces a single matrix. At each of the heights used for online convolution the chosen matrix has an integral width without rounding. The [formal construction](../lean/CirculantEntropy/Online.lean) combines the matrices in a single vector. The vector does not depend on the algorithm or the word size.

In the online problem, first fix the input outside a block. The [transfer message](../lean/CirculantEntropy/ProbeModel.lean) lets a decoder recover a high-entropy output block, so [many cells](../lean/CirculantEntropy/ProbeLower.lean) must be listed on average. If the same address is used both before and after a gap with no visit in between, the elapsed time identifies the scale. That observation [bounds the total weight](../lean/CirculantEntropy/ProbeUpper.lean). The [finite choice of scales](../lean/CirculantEntropy/ProbeSchedule.lean) works for every stream length at least two to the power 64. Finally, [averaging over random tapes](../lean/CirculantEntropy/ProbeRandom.lean) gives one input with the desired expected cost.

[Section 8](../paper/sections/08-verification.tex) explains differences in the intermediate arguments. The formalization uses a one-sided perturbation in the Gaussian estimate. The paper uses a derivative on a fixed subspace.

[Theorem map](theorem-map.md) · [Paper](../output/pdf/CirculantEntropy.pdf)
