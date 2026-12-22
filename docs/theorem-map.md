# Theorem map

[Paper](../output/pdf/CirculantEntropy.pdf) · [Statement file](../lean/Challenge.lean) · [All public results](lean-index.md) · [Machine-readable map](../formalization.yaml)

Lean proves both conditional entropy bounds of Theorem 1.1, the real-matrix conclusion of MathOverflow 176987, Theorem 1.2 including its average assertion, and Conjecture 1 of Clifford, Jalsenius and Sach with floor rounding. It also proves the necessary row-count bound in Section 1, the block counts in Section 2, the expected probe lower bound in Corollary 7.1, and the exact two-bit calculation in Section 8.

## Which assertion is being answered?

The [question](https://mathoverflow.net/questions/176987) and [clarification](https://mathoverflow.net/questions/176987#comment585709_176987) specify the first rows, a real product and an eventual lower bound. The integer $s$ must satisfy $0\lt s\lt n$. With $s=\lfloor 10n/\log n\rfloor$ and $n\ge2$, this is equivalent to $n\ge22027$. The argument uses $22026\lt e^{10}\lt 22027$. The circulant and input vector correspond to independent uniform strings. The two entropy calculations are [`Circulant.Conditional.entropy_matrix`](../lean/CirculantEntropy/SourceComparison.lean#L95) and [`Circulant.Conditional.entropy_bits`](../lean/CirculantEntropy/SourceComparison.lean#L90).

The [catalogue declaration](https://github.com/lefttosolve2/open-math-agents/blob/9066dfe296d65c8f18b0add01bae73ccf69ab597/statements/mo-176987.lean#L41-L72) has an existential variable N that occurs nowhere in its body. Its [local definition](../lean/CirculantEntropy/Definitions.lean) is therefore stronger in its range of dimensions. It requires the unconditional bound even when the first rows include entire periods. For instance, $s=28$ when $n=2$. The [merged proof](https://github.com/lefttosolve2/open-math-agents/pull/294562) ([source](https://github.com/lefttosolve2/open-math-agents/blob/6d773a649d316c25807062147ccc8d16cd720d7b/proofs/mo-176987.lean)) establishes the catalogue conclusion. Theorems 1.1 and 1.2 in this paper include additional conditional and matrix assertions.

* [`Circulant.Conditional.catalogue_iff_all`](../lean/CirculantEntropy/SourceComparison.lean#L28) extracts the bound for every $n\ge2$ and constructs an unused witness in the other direction.
* [`Circulant.Conditional.original_of_catalogue`](../lean/CirculantEntropy/SourceComparison.lean#L38) takes the catalogue assertion as a hypothesis. It uses the exact cutoff and equality of entropies under the integer-to-real embedding. It does not apply the unconditional proof of the source problem.
* [`Circulant.Conditional.original`](../lean/CirculantEntropy/SourceComparison.lean#L42) discharges that hypothesis using [`OMA.solution`](../lean/CirculantEntropy/Entropy.lean#L760). [`Circulant.Conditional.real_bound`](../lean/CirculantEntropy/RealProduct.lean#L50) also states the result at every eligible dimension.

[Clifford, Jalsenius and Sach, Conjecture 1](https://arxiv.org/pdf/1504.00834#page=16) is a second question. We use their [integer rounding convention](https://arxiv.org/pdf/1504.00834#page=6), taking the floor. The fixed constants are $1$ and $1/300$. For $h=1$ the width is zero. For $h=2^e$ the width is exactly $he$. The application to the online model uses only those powers.


## The 25 comparison statements

The entry points below have independent statements in [Challenge](../lean/Challenge.lean) and proofs in [Solution](../lean/Solution.lean). Lake.Check compares types and referenced definitions. Follow a declaration for its proof or use the [module index](lean-index.md) for the intermediate estimates.

| Statement or proof step | Declaration |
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
| MathOverflow 176987. Eventual bound with 0 < s < n, first rows and real products | [`CirculantClaim.original`](../lean/Solution.lean#L146) |
| MathOverflow 176987. The real-product assertion for every n at least 22027 | [`CirculantClaim.real_bound`](../lean/Solution.lean#L149) |
| Section 2. Conditional entropy for log n at most 99 | [`CirculantClaim.parity_range`](../lean/Solution.lean#L155) |
| Section 2. Conditional entropy for 99 < log n ≤ 250 | [`CirculantClaim.middle_range`](../lean/Solution.lean#L160) |
| Equation (1.4). Shared-input pair count after clearing the normalization | [`CirculantClaim.collisions`](../lean/Solution.lean#L165) |
| Section 7. Matrix bound for every natural height, with zero width at heights zero and one | [`CirculantClaim.all_heights`](../lean/Solution.lean#L171) |
| Clifford, Jalsenius and Sach, Conjecture 1. One pair of positive constants for every positive height | [`CirculantClaim.cjs`](../lean/Solution.lean#L177) |
| Section 7. Exact width at a power of two | [`CirculantClaim.width_pow`](../lean/Solution.lean#L183) |
| Section 7. A Toeplitz matrix of height 2^e and width e times 2^e | [`CirculantClaim.power_matrix`](../lean/Solution.lean#L186) |
| Corollary 7.1, Step 1. One binary vector realizing high-entropy blocks at all prescribed separated scales | [`CirculantClaim.simultaneous`](../lean/Solution.lean#L192) |
| Section 8. Conditional entropy 11/8 bits and shared-input collision probability 15/32 | [`CirculantClaim.two_bits`](../lean/Solution.lean#L203) |
| Corollary 7.1. For N ≥ 2^64 there is one binary F for all w ≥ 1 and all exact algorithms in the stated model. Some input has expected total probe count at least N(log₂ N)²/(2073600 w log₂ log₂ N). | [`CirculantClaim.online`](../lean/Solution.lean#L310) |
| Section 1. Range and entropy upper bounds for every positive string length and every row count, and the necessary row count for n/10 bits. | [`CirculantClaim.row_count`](../lean/Solution.lean#L330) |
| Section 2. Exact annihilation count for every nonzero row and strict bounds for failure of full row rank in the 22 blocks. | [`CirculantClaim.block_count`](../lean/Solution.lean#L352) |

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
| Section 1 | [`Circulant.RowCount.coordinate`](../lean/CirculantEntropy/ProbeRows.lean#L21) gives the integer range and [`Circulant.RowCount.range_size`](../lean/CirculantEntropy/ProbeRows.lean#L36) counts the possible outputs. [`Circulant.RowCount.entropy_range`](../lean/CirculantEntropy/ProbeRows.lean#L52) bounds their entropy. |
| Section 2 | [`Circulant.BlockCount.exact_count`](../lean/CirculantEntropy/BlockCount.lean#L70) counts annihilating first rows and [`Circulant.BlockCount.bad_bound`](../lean/CirculantEntropy/BlockCount.lean#L82) gives the strict exceptional probability estimates. |
| Corollary 7.1, scales | [`BinaryToeplitz.Online.Schedule.fit`](../lean/CirculantEntropy/ProbeSchedule.lean#L77) and [`BinaryToeplitz.Online.Schedule.separated`](../lean/CirculantEntropy/ProbeSchedule.lean#L100) prove that the intervals fit and that different scales have disjoint delay ranges. |
| Corollary 7.1, encoding | [`BinaryToeplitz.Online.decode`](../lean/CirculantEntropy/ProbeModel.lean#L139) proves that the transfer message suffices for the subsequent replies. [`BinaryToeplitz.Online.block_entropy`](../lean/CirculantEntropy/ProbeInput.lean#L134) and [`BinaryToeplitz.Online.transfer_lower`](../lean/CirculantEntropy/ProbeLower.lean#L37) bound the average number of transferred addresses. |
| Corollary 7.1, counting | [`BinaryToeplitz.Online.one_probe`](../lean/CirculantEntropy/ProbeWeight.lean#L69) bounds the total weight at a cell and update. [`BinaryToeplitz.Online.weighted_total`](../lean/CirculantEntropy/ProbeUpper.lean#L36) sums the weights. |
| Corollary 7.1, expected cost | [`BinaryToeplitz.Online.deterministic`](../lean/CirculantEntropy/ProbeLog.lean#L76) gives the deterministic average. [`BinaryToeplitz.Online.online_convolution`](../lean/CirculantEntropy/ProbeRandom.lean#L49) selects an input under independent random tapes. |

## Proofs and computations outside the comparison

| Passage | Evidence and limits |
| --- | --- |
| Section 1, literature comparison | The comparison with the unrestricted detecting matrices of Cantor and Mills is a citation. The elementary row-count bound is proved separately. |
| Section 2, auxiliary estimates in the exposition | The exact one-row count and the strict probability estimates for 22 blocks are formalized in block_count. The paper also gives a cyclic-polynomial argument and intermediate numerical relaxations. Lean derives the entropy bounds without separately stating each of those steps. |
| Proposition 3.1, Lemma 4.1 and Proposition 5.1 in their precise paper forms | The formal proof of (1.4) bounds the integral of the collision expression directly. It does not need an independent volume theorem for the exceptional set. The paper gives a second-moment identity by differentiation and a covolume bound. Lean uses a one-sided perturbation, a lower bound on translated sums and a finite ideal sum. |
| Section 8, enumeration through length eight | The exact example for two bits is proved in Lean. The remaining finite enumeration is a Python calculation. |

[Proof outline](proof-outline.md) · [Reproduce](reproducibility.md) · [Verification](../verification/README.md)
