# Entropy of partial circulant products and binary Toeplitz matrices

**Chen Yanxi** · Lean 4.35.0 · [Release v1.2.0](https://github.com/yxchen-leo/circulant-entropy/releases/tag/v1.2.0) · [Manuscript](https://github.com/yxchen-leo/circulant-entropy/blob/d35d04ed6a4b8a8f9effd9274917a2fda978c8ef/output/pdf/CirculantEntropy.pdf) · [Complete development](https://github.com/yxchen-leo/circulant-entropy/tree/d35d04ed6a4b8a8f9effd9274917a2fda978c8ef)

[Statement file](lean/Challenge.lean) · [Solutions](lean/Solution.lean) · [Comparator](lean/comparator.json) · [Metadata](formalization.yaml) · [Paper correspondence](https://github.com/yxchen-leo/circulant-entropy/blob/d35d04ed6a4b8a8f9effd9274917a2fda978c8ef/docs/theorem-map.md)

The first floor(10n/ln n) cyclic correlations of two independent uniform binary strings of length n at least two have at least n/10 bits of entropy conditional on either string, averaged over the given string. We also bound the necessary row count, count exceptional rectangular blocks and construct binary Toeplitz matrices with high output entropy. For each N at least 2^64, a single binary convolution vector forces a lower bound on the expected number of probes on some input for every positive word size and every zero-error online protocol with input-independent randomness and measurable costs up to null sets.

Let $X,V$ be independent uniform binary strings of length $n\ge 2$. For a positive integer $s$, let $Y_s$ consist of $s$ consecutive cyclic correlations,

$$
Y_s=\left(\sum_{j=0}^{n-1}X_j V_{j+i}\right)_{0\le i\lt s}.
$$

Subscripts are read modulo $n$. The sums are over the integers, and rows repeat when $s\gt n$. Theorem 1.1 gives

$$
H(Y_s)\ge H(Y_s\mid V)=H(Y_s\mid X)\ge n/10
$$

in bits whenever $s\ge\lfloor 10n/\log n\rfloor$. For $\log n>250$ it suffices to take $s\ge\lfloor 15n/(2\log n)\rfloor$. These row thresholds use natural logarithms. Conditional entropy averages over the known string.

For $h\ge2$ and $n=\lfloor h\log_2 h\rfloor$, Theorem 1.2 gives a binary Toeplitz matrix of height $h$ and width $n$ with $H(MV)\ge n/150\ge h\log_2 h/300$. The lower bound $n/150$ also holds on average over the choice of a uniform circulant first row, independently of $V$. See the [MathOverflow question](https://mathoverflow.net/questions/176987) and [Conjecture 1 of Clifford, Jalsenius and Sach](https://arxiv.org/pdf/1504.00834#page=16).

The [previous registration](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000181&version=2) compares 22 statements. This version keeps them and adds three. The row-count estimate bounds the number of rows required for the output to carry at least n/10 bits. The rectangular-block count controls the exceptional first rows. For online convolution, the vector is chosen before the word size or algorithm. The input can depend on both, and the expectation is over the algorithm's random tape.

## Compared statements

- `CirculantClaim.conditional_bound`. Theorem 1.1. Conditional and unconditional bounds throughout both ranges.
- `CirculantClaim.matrix_exists`. Theorem 1.2. A single matrix with both lower bounds.
- `CirculantClaim.matrix_average`. Theorem 1.2. Average over the first row.
- `CirculantClaim.correlation`. Equation (1.1). Change of summation index from the matrix product.
- `CirculantClaim.entropy_bits`. Section 8. Entropy of a uniform string.
- `CirculantClaim.entropy_matrix`. Section 8. Entropy of a nonempty prefix of the random circulant.
- `CirculantClaim.real_agrees`. Sections 1 and 8. Real and integer products have the same entropy.
- `CirculantClaim.cutoff`. Section 1. The prescribed number of rows is less than n precisely from n = 22027.
- `CirculantClaim.catalogue_iff_all`. Section 8. The unused existential in the catalogue is equivalent to no size threshold beyond two.
- `CirculantClaim.catalogue_solution`. Section 8. Unconditional entropy for all n at least two in the catalogue convention.
- `CirculantClaim.original_of_catalogue`. Section 8. An answer to the catalogue suffices for the eventual real-product assertion.
- `CirculantClaim.original`. MathOverflow 176987. Eventual bound with 0 < s < n, first rows and real products.
- `CirculantClaim.real_bound`. MathOverflow 176987. The real-product assertion for every n at least 22027.
- `CirculantClaim.parity_range`. Section 2. Conditional entropy for log n at most 99.
- `CirculantClaim.middle_range`. Section 2. Conditional entropy for 99 < log n ≤ 250.
- `CirculantClaim.collisions`. Equation (1.4). Shared-input pair count after clearing the normalization.
- `CirculantClaim.all_heights`. Section 7. Matrix bound for every natural height, with zero width at heights zero and one.
- `CirculantClaim.cjs`. Clifford, Jalsenius and Sach, Conjecture 1. One pair of positive constants for every positive height.
- `CirculantClaim.width_pow`. Section 7. Exact width at a power of two.
- `CirculantClaim.power_matrix`. Section 7. A Toeplitz matrix of height 2^e and width e times 2^e.
- `CirculantClaim.simultaneous`. Corollary 7.1, Step 1. One binary vector realizing high-entropy blocks at all prescribed separated scales.
- `CirculantClaim.two_bits`. Section 8. Conditional entropy 11/8 bits and shared-input collision probability 15/32.
- `CirculantClaim.online`. Corollary 7.1. For N ≥ 2^64 there is one binary F for all w ≥ 1 and all exact algorithms in the stated model. Some input has expected total probe count at least N(log₂ N)²/(2073600 w log₂ log₂ N).
- `CirculantClaim.row_count`. Section 1. Range and entropy upper bounds for every positive string length and every row count, and the necessary row count for n/10 bits.
- `CirculantClaim.block_count`. Section 2. Exact annihilation count for every nonzero row and strict bounds for failure of full row rank in the 22 blocks.

The Left to Solve statement quantifies over all n at least two and does not use its existential N. The original question is eventual and requires a nonempty proper prefix. Lean proves the implication and the exact cutoff 22027. The formal analytic estimates use an integral majorant and a one-sided perturbation. The formal probe model requires a random tape law independent of the input, almost-sure correctness on each input and a measurable cost up to null sets. The paper gives additional geometric arguments and finite examples listed below.

## Verification

The only allowed axioms are `Classical.choice`, `Quot.sound` and `propext`. The independent statement file imports no proof modules. Its 25 placeholders specify the questions. The solution supplies the proofs. The configuration, sources of the proofs and pinned dependencies are identical to those in the linked release.

From the repository root, with Git and elan installed, run the following commands. The final command uses Linux with bubblewrap and user namespaces enabled.

```sh
cd lean
lake exe cache get
lake build Challenge Solution
lake comparator --config comparator.json
```

For additional axiom reports and portable replay, use the [verification instructions](https://github.com/yxchen-leo/circulant-entropy/blob/d35d04ed6a4b8a8f9effd9274917a2fda978c8ef/docs/reproducibility.md) in the source release. The [workflow](.github/workflows/palomar.yml) calls the full Palomar mechanical preflight.

## Authorship and use

Chen Yanxi is the author and maintainer. OpenAI Codex assisted extensively in research, proof development, writing and validation. [Contributions](https://github.com/yxchen-leo/circulant-entropy/blob/d35d04ed6a4b8a8f9effd9274917a2fda978c8ef/docs/contributions.md) and [formalization.yaml](formalization.yaml) record the sources, earlier results and model attribution. Independent peer review is unconfirmed and priority is unknown.

The contents of this branch are distributed under [Apache-2.0](LICENSE). See [NOTICE](NOTICE) for attribution. The manuscript retains its separate copyright.
