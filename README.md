# Entropy of partial circulant products and binary Toeplitz matrices

**Chen Yanxi** · Version 1.1.0 · 20 December 2026 · 14 pages

[Read the paper](output/pdf/CirculantEntropy.pdf) · [TeX](paper/main.tex) · [Theorem map](docs/theorem-map.md) · [Lean proofs](lean/Solution.lean) · [Verification record](verification/README.md) · [Releases](https://github.com/yxchen-leo/circulant-entropy/releases)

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

## Which question does this solve?

The [original question](https://mathoverflow.net/questions/176987) concerns the first rows of a circulant, with fewer rows than columns and ordinary real multiplication. Its bound holds for every eligible $n\ge2$, starting at $n=22027$. The [Left to Solve statement](https://github.com/lefttosolve2/open-math-agents/blob/9066dfe296d65c8f18b0add01bae73ccf69ab597/statements/mo-176987.lean#L41-L72) quantifies over all $n\ge2$ because the proposed threshold never appears in the condition. Its [proof](https://github.com/lefttosolve2/open-math-agents/pull/294562) was merged. The [Lean implication](lean/CirculantEntropy/SourceComparison.lean) passes from that stronger statement to the precise original problem, including the row restriction and real multiplication.

## Reading the proof

[Theorems 1.1 and 1.2](lean/CirculantEntropy/EntropyTheorems.lean) include the conditional bounds and a Toeplitz matrix with high output entropy. The [average assertion](lean/CirculantEntropy/Toeplitz.lean) explains why one first row suffices. In Corollary 7.1, Lean constructs a [common vector](lean/CirculantEntropy/Online.lean) for given scales satisfying the size and separation conditions. **The cost lower bound for online convolution has a written proof.** The [two-bit example](lean/CirculantEntropy/TwoBits.lean) has an exact Lean proof and a separate [enumeration](computations/finite.py).

The [proof outline](docs/proof-outline.md) follows the sections. The [Lean guide](lean/README.md) describes the 22 independent [statements](lean/Challenge.lean) and their proofs. The [index](docs/lean-index.md) and [machine-readable map](formalization.yaml) include 431 further declarations checked for axiom dependencies and kernel replay.

## Reproduce the results

With Git, Python 3.10 or later, elan and either Tectonic or XeLaTeX, run the following from the repository root.

```sh
cd lean
lake exe cache get
cd ..
python scripts/verify_all.py
```

To run just the exact examples, use `python scripts/check_computations.py`. For individual checks, an offline Mathlib checkout or the source package, see the [reproduction guide](docs/reproducibility.md). A PDF build leaves the checked-in manuscript unchanged.

## Attribution and citation

This manuscript and its accompanying formalization used OpenAI Codex (GPT-6) extensively. OpenAI Codex (gpt-6.3-astra) assisted with this revision. [Contributions and sources](docs/contributions.md) describes the roles of earlier contributors, the source history and AI assistance. This repository makes no claim of priority or peer review.

For the paper use the [BibTeX entry](citation.bib). The [citation file](CITATION.cff) also identifies the software version. [History](HISTORY.md) records the changes in this edition.

## Rights

The software, including the Lean code, computations, verification scripts and workflow, is distributed under the [Apache License, Version 2.0](LICENSE). The manuscript, its TeX sources and the PDF are © 2026 Chen Yanxi. **All rights reserved for the manuscript.** See [NOTICE](NOTICE) for the boundary and the upstream notices.
