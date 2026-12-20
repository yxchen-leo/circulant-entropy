# Entropy of partial circulant products and binary Toeplitz matrices

**Chen Yanxi** · Lean 4.35.0 · [Release v1.1.0](https://github.com/yxchen-leo/circulant-entropy/releases/tag/v1.1.0) · [Manuscript](https://github.com/yxchen-leo/circulant-entropy/blob/0f006f11276544efce2be28333bef13f280ebcc5/output/pdf/CirculantEntropy.pdf) · [Complete development](https://github.com/yxchen-leo/circulant-entropy/tree/0f006f11276544efce2be28333bef13f280ebcc5)

[Statement file](lean/Challenge.lean) · [Solutions](lean/Solution.lean) · [Comparator](lean/comparator.json) · [Metadata](formalization.yaml) · [Paper correspondence](https://github.com/yxchen-leo/circulant-entropy/blob/0f006f11276544efce2be28333bef13f280ebcc5/docs/theorem-map.md)

The conditional entropy of a partial cyclic correlation of two independent uniform binary strings is at least n/10 bits with floor(10n / ln n) rows, for either conditioning choice. A binary Toeplitz matrix of height h and width floor(h log₂ h) attains at least h log₂ h / 300 bits on a uniform binary input.

[MathOverflow 176987](https://mathoverflow.net/questions/176987) asks for a real product with the [first rows](https://mathoverflow.net/questions/176987#comment585709_176987) and sufficiently large dimension. In the [catalogue statement](https://github.com/lefttosolve2/open-math-agents/blob/9066dfe296d65c8f18b0add01bae73ccf69ab597/statements/mo-176987.lean#L67-L72) the existential threshold is unused. The catalogue bound must hold for every $n\ge 2$, allowing repetitions. The proof derives the original claim from that stronger statement using the exact cutoff $n\ge 22027$ and the equality of the two entropies under real embedding.

This revision of the [first version](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000181&version=1) also gives explicit constants and a rounding convention for [Conjecture 1 of Clifford, Jalsenius and Sach](https://arxiv.org/pdf/1504.00834#page=16). Lean checks the simultaneous embedding of the matrices at separated scales, including the sign of the shifts. The online decoding argument and cost lower bound are proved in the article.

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

The catalogue quantifies over all n at least two. Its existential N is unused. The original question is eventual, with a nonempty proper prefix. Lean proves the implication and the exact cutoff 22027. The formal analytic estimates use an integral majorant and a one-sided perturbation. The separate covolume and volume arguments, the cost model and the counting proof of Corollary 7.1 are on paper.

## Verification

The only allowed axioms are `Classical.choice`, `Quot.sound` and `propext`. The independent statement file imports no proof modules. Its 22 placeholders specify the questions. The solution supplies the proofs. The configuration, sources of the proofs and pinned dependencies are identical to those in the linked release.

From the repository root, with Git and elan installed, run the following commands. The final command uses Linux with bubblewrap and user namespaces enabled.

```sh
cd lean
lake exe cache get
lake build Challenge Solution
lake comparator --config comparator.json
```

For additional axiom reports and portable replay, use the [verification instructions](https://github.com/yxchen-leo/circulant-entropy/blob/0f006f11276544efce2be28333bef13f280ebcc5/docs/reproducibility.md) in the source release. The [workflow](.github/workflows/palomar.yml) calls the full Palomar mechanical preflight.

## Authorship and use

Chen Yanxi is the author and maintainer. OpenAI Codex assisted extensively in research, proof development, writing and validation. [Contributions](https://github.com/yxchen-leo/circulant-entropy/blob/0f006f11276544efce2be28333bef13f280ebcc5/docs/contributions.md) and [formalization.yaml](formalization.yaml) record the sources, earlier results and model attribution. Independent peer review is unconfirmed and priority is unknown.

The contents of this branch are distributed under [Apache-2.0](LICENSE). See [NOTICE](NOTICE) for attribution. The manuscript retains its separate copyright.
