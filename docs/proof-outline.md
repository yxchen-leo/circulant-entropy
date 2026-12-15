# Proof outline

## Correlations and collisions

[Section 1](../paper/sections/01-correlations.tex) conditions on one string and compares two independent copies of the other. Jensen's inequality turns the averaged collision probability into an entropy lower bound. Reflection exchanges the two conditioning variables. Appending rows preserves the lower bound.

## Three ranges

[Section 2](../paper/sections/02-finite-ranges.tex) handles $\log n\le99$ by binary projection and the next range up to 250 by Fourier averaging modulo sixteen. For larger $n$, [Section 3](../paper/sections/03-projection.tex) groups the correlations using a signed cyclic shift. Fourier inversion reduces the estimate to controlling frequencies at which a lattice has large Gaussian mass.

[Section 4](../paper/sections/04-gaussian-mass.tex) extracts an invariant subspace of small covolume. [Section 5](../paper/sections/05-exceptional-frequencies.tex) relates the invariant subspaces to lines over a cyclotomic field and bounds the exceptional volume by counting denominator ideals. [Section 6](../paper/sections/06-entropy-bound.tex) combines the exceptional and regular estimates.

## The Toeplitz application

[Section 7](../paper/sections/07-toeplitz.tex) partitions the rows into at most fifteen blocks. Conditional subadditivity and cyclic symmetry give a lower bound on average over first rows. Fixing a suitable first row produces a single matrix. The online computation model and Corollary 7.1 are proved on paper.

[Section 8](../paper/sections/08-verification.tex) explains differences in the intermediate arguments. The formalization uses a one-sided perturbation in the Gaussian estimate. The paper uses a derivative on a fixed subspace.

[Theorem map](theorem-map.md) · [Paper](../output/pdf/CirculantEntropy.pdf)
