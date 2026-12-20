# Theorem map

[Paper](../output/pdf/CirculantEntropy.pdf) · [Statement file](../lean/Challenge.lean) · [All public results](lean-index.md) · [Machine-readable map](../formalization.yaml)

Lean proves both conditional entropy bounds of Theorem 1.1, the real-matrix conclusion of MathOverflow 176987, Theorem 1.2 including its average assertion, and Conjecture 1 of Clifford, Jalsenius and Sach with floor rounding. It also gives a common vector for given separated scales in Section 7 and the exact two-bit calculation in Section 8.

## Which assertion is being answered?

The [question](https://mathoverflow.net/questions/176987) and [clarification](https://mathoverflow.net/questions/176987#comment585709_176987) specify the first rows, a real product and an eventual lower bound. The integer $s$ must satisfy $0\lt s\lt n$. With $s=\lfloor 10n/\log n\rfloor$ and $n\ge2$, this is equivalent to $n\ge22027$. The argument uses $22026\lt e^{10}\lt 22027$. The circulant and input vector correspond to independent uniform strings. The two entropy calculations are [`Circulant.Conditional.entropy_matrix`](../lean/CirculantEntropy/SourceComparison.lean#L95) and [`Circulant.Conditional.entropy_bits`](../lean/CirculantEntropy/SourceComparison.lean#L90).

The [catalogue declaration](https://github.com/lefttosolve2/open-math-agents/blob/9066dfe296d65c8f18b0add01bae73ccf69ab597/statements/mo-176987.lean#L41-L72) has an existential variable N that occurs nowhere in its body. Its [local definition](../lean/CirculantEntropy/Definitions.lean) is therefore stronger in its range of dimensions. It requires the unconditional bound even when the first rows include entire periods. For instance, $s=28$ when $n=2$. The [merged proof](https://github.com/lefttosolve2/open-math-agents/pull/294562) ([source](https://github.com/lefttosolve2/open-math-agents/blob/6d773a649d316c25807062147ccc8d16cd720d7b/proofs/mo-176987.lean)) establishes the catalogue conclusion. Theorems 1.1 and 1.2 in this paper include additional conditional and matrix assertions.

* [`Circulant.Conditional.catalogue_iff_all`](../lean/CirculantEntropy/SourceComparison.lean#L28) extracts the bound for every $n\ge2$ and constructs an unused witness in the other direction.
* [`Circulant.Conditional.original_of_catalogue`](../lean/CirculantEntropy/SourceComparison.lean#L38) takes the catalogue assertion as a hypothesis. It uses the exact cutoff and equality of entropies under the integer-to-real embedding. It does not apply the unconditional proof of the source problem.
* [`Circulant.Conditional.original`](../lean/CirculantEntropy/SourceComparison.lean#L42) discharges that hypothesis using [`OMA.solution`](../lean/CirculantEntropy/Entropy.lean#L760). [`Circulant.Conditional.real_bound`](../lean/CirculantEntropy/RealProduct.lean#L50) also states the result at every eligible dimension.

[Clifford, Jalsenius and Sach, Conjecture 1](https://arxiv.org/pdf/1504.00834#page=16) is a second question. We use their [integer rounding convention](https://arxiv.org/pdf/1504.00834#page=6), taking the floor. The fixed constants are $1$ and $1/300$. For $h=1$ the width is zero. For $h=2^e$ the width is exactly $he$. The application to the online model uses only those powers.

## The 22 comparison statements

The entry points below have independent statements in [Challenge](../lean/Challenge.lean) and proofs in [Solution](../lean/Solution.lean). Lake.Check compares types and referenced definitions. Follow a declaration for its proof or use the [module index](lean-index.md) for the intermediate estimates.

| Statement | Declaration and proof |
| --- | --- |
| Theorem 1.1. Conditional and unconditional bounds throughout both ranges | [`CirculantClaim.conditional_bound`](../lean/Solution.lean#L66) |
| Theorem 1.2. A single matrix with both lower bounds | [`CirculantClaim.matrix_exists`](../lean/Solution.lean#L76) |
| Theorem 1.2. Average over the first row | [`CirculantClaim.matrix_average`](../lean/Solution.lean#L84) |
| Equation (1.1). Change of summation index from the matrix product | [`CirculantClaim.correlation`](../lean/Solution.lean#L117) |
| Section 8. Entropy of a uniform string | [`CirculantClaim.entropy_bits`](../lean/Solution.lean#L122) |
| Section 8. Entropy of a nonempty prefix of the random circulant | [`CirculantClaim.entropy_matrix`](../lean/Solution.lean#L125) |
| Sections 1 and 8. Real and integer products have the same entropy | [`CirculantClaim.real_agrees`](../lean/Solution.lean#L129) |
| Section 1. The prescribed number of rows is less than n precisely from n = 22027 | [`CirculantClaim.cutoff`](../lean/Solution.lean#L133) |
| Section 8. The unused existential in the catalogue is equivalent to no size threshold beyond two | [`CirculantClaim.catalogue_iff_all`](../lean/Solution.lean#L136) |
| Section 8. Unconditional entropy for all n at least two in the catalogue convention | [`CirculantClaim.catalogue_solution`](../lean/Solution.lean#L140) |
| Section 8. An answer to the catalogue suffices for the eventual real-product assertion | [`CirculantClaim.original_of_catalogue`](../lean/Solution.lean#L143) |
| MathOverflow 176987. Eventual bound with 0 &lt; s &lt; n, first rows and real products | [`CirculantClaim.original`](../lean/Solution.lean#L146) |
| MathOverflow 176987. The real-product assertion for every n at least 22027 | [`CirculantClaim.real_bound`](../lean/Solution.lean#L149) |
| Section 2. Conditional entropy for log n at most 99 | [`CirculantClaim.parity_range`](../lean/Solution.lean#L155) |
| Section 2. Conditional entropy for 99 &lt; log n ≤ 250 | [`CirculantClaim.middle_range`](../lean/Solution.lean#L160) |
| Equation (1.4). Shared-input pair count after clearing the normalization | [`CirculantClaim.collisions`](../lean/Solution.lean#L165) |
| Section 7. Matrix bound for every natural height, with zero width at heights zero and one | [`CirculantClaim.all_heights`](../lean/Solution.lean#L171) |
| Clifford, Jalsenius and Sach, Conjecture 1. One pair of positive constants for every positive height | [`CirculantClaim.cjs`](../lean/Solution.lean#L177) |
| Section 7. Exact width at a power of two | [`CirculantClaim.width_pow`](../lean/Solution.lean#L183) |
| Section 7. A Toeplitz matrix of height 2^e and width e times 2^e | [`CirculantClaim.power_matrix`](../lean/Solution.lean#L186) |
| Corollary 7.1, Step 1. One binary vector realizing high-entropy blocks at all prescribed separated scales | [`CirculantClaim.simultaneous`](../lean/Solution.lean#L192) |
| Section 8. Conditional entropy 11/8 bits and shared-input collision probability 15/32 | [`CirculantClaim.two_bits`](../lean/Solution.lean#L203) |

## Intermediate estimates and alternate proofs

| Paper | What is checked |
| --- | --- |
| Equations (1.2) and (1.3) | [`Circulant.Conditional.interchange`](../lean/CirculantEntropy/ConditionalEntropy.lean#L122) uses $j\mapsto n-1-j$ on both strings, equivalent up to a common rotation to $j\mapsto-j$. [`Circulant.Conditional.collision_entropy`](../lean/CirculantEntropy/ConditionalEntropy.lean#L32) derives a conditional entropy bound from an upper bound on the unnormalized collision count. |
| Sections 2 and 6 | [`Circulant.Conditional.small`](../lean/CirculantEntropy/ConditionalEntropy.lean#L209), [`Circulant.Conditional.medium`](../lean/CirculantEntropy/ConditionalEntropy.lean#L249) and [`Circulant.Conditional.fewer_rows`](../lean/CirculantEntropy/ConditionalEntropy.lean#L405) cover the three ranges. [`EntropyPaper.monotone`](../lean/CirculantEntropy/EntropyTheorems.lean#L26) allows any longer prefix. |
| Proposition 3.1 | [`Osc.proj_eq`](../lean/CirculantEntropy/Fourier.lean#L808) transfers equality to the projection. [`Osc.pair_bound`](../lean/CirculantEntropy/Fourier.lean#L864) gives the bound after integration, with a factor $2^{3n}$ for the three input strings. |
| Lemma 4.1 | [`SmallMass.reverse`](../lean/CirculantEntropy/Gaussian.lean#L842) gives a shift-invariant subspace and a uniform lower bound greater than one for the mass of finite subsets of translated sections. This is the input used in the proof of the exceptional integral bound. |
| Proposition 5.1 | [`CountIdeals.bound`](../lean/CirculantEntropy/Ideals.lean#L121) uses a finite ideal sum bounded by the exponential of twice the rank. [`Negacyclic.Frame.exceptional`](../lean/CirculantEntropy/Exceptional.lean#L515) bounds the integral of a continuous function, using an additive exceptional term. |
| Theorem 1.2 | [`BinaryToeplitz.average`](../lean/CirculantEntropy/Toeplitz.lean#L250) gives the mean over first rows and [`BinaryToeplitz.fixed_row`](../lean/CirculantEntropy/Toeplitz.lean#L260) extracts one row. The same matrix satisfies both inequalities. |
| Corollary 7.1 | [`BinaryToeplitz.Online.position_bounds`](../lean/CirculantEntropy/Online.lean#L22) and [`BinaryToeplitz.Online.same_entry`](../lean/CirculantEntropy/Online.lean#L29) validate the placement indices and compatibility. [`BinaryToeplitz.Online.simultaneous`](../lean/CirculantEntropy/Online.lean#L63) combines the power-of-two entropy bound with these placements. |
| Two-bit example | [`Circulant.Conditional.Example.tally`](../lean/CirculantEntropy/TwoBits.lean#L28) counts all sixteen fibres with multiplicity. [`Circulant.Conditional.Example.period_two`](../lean/CirculantEntropy/TwoBits.lean#L16) reduces every longer list to two rows. |

## Proofs and computations outside the comparison

| Passage | Evidence and limits |
| --- | --- |
| Section 1, order of the row count and literature comparison | The alphabet upper bound and the comparison with Cantor and Mills supply background in the manuscript. |
| Section 2, specific estimates in the exposition | Lean proves both entropy ranges. The paper uses full rectangular blocks for the second estimate. The displayed rank-event bound and each numerical relaxation are not separate comparison targets. |
| Proposition 3.1, Lemma 4.1 and Proposition 5.1 in their precise paper forms | The formal proof of (1.4) bounds the integral of the collision expression directly. It does not need an independent volume theorem for the exceptional set. The paper gives a second-moment identity by differentiation and a covolume bound. Lean uses a one-sided perturbation, a lower bound on translated sums and a finite ideal sum. |
| Corollary 7.1, the lower bound on probes | The proof of existence of the common vector assumes scale separation and fit. The asymptotic choice of scales, decoder, code lengths, charging argument and reduction to randomized algorithms are on paper. |
| Section 8, enumeration through length eight | The exact example for two bits is proved in Lean. The remaining finite enumeration is a Python calculation. |

[Proof outline](proof-outline.md) · [Reproduce](reproducibility.md) · [Verification](../verification/README.md)
