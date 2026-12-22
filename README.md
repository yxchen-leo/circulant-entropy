# Entropy of partial circulant products and binary Toeplitz matrices

**Chen Yanxi** · Version 1.2.0 · 22 December 2026 · 15 pages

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

[Theorems 1.1 and 1.2](lean/CirculantEntropy/EntropyTheorems.lean) give the conditional entropy bounds and the high-entropy Toeplitz matrix. The [average over first rows](lean/CirculantEntropy/Toeplitz.lean) explains why one row suffices. The [row-count estimate](lean/CirculantEntropy/ProbeRows.lean) bounds the output entropy from above, without any independence assumption on the rows. The [block calculation](lean/CirculantEntropy/BlockCount.lean) counts the rows that annihilate a rectangular block and gives the strict bounds in Section 2.

**One string works for every word size.** For each $N$ at least $2^{64}$ there is a binary string of length $N$ such that, for every positive word size $w$ and every zero-error algorithm in the stated model, some input forces at least

$$
\frac{N(\log_2 N)^2}{2073600\,w\log_2\log_2 N}
$$

expected probes. [Corollary 7.1](paper/sections/07-toeplitz.tex) gives the argument. The [independent statement](lean/Challenge.lean) specifies the adaptive decision trees. The proof [chooses the scales](lean/CirculantEntropy/ProbeSchedule.lean), [recovers the outputs](lean/CirculantEntropy/ProbeModel.lean), [counts probes](lean/CirculantEntropy/ProbeUpper.lean) and [averages over random tapes](lean/CirculantEntropy/ProbeRandom.lean).

The exact [two-bit calculation](lean/CirculantEntropy/TwoBits.lean) is also checked by a separate [enumeration](computations/finite.py).

The [proof outline](docs/proof-outline.md) follows the sections. The [Lean guide](lean/README.md) describes the 25 independent [statements](lean/Challenge.lean) and their proofs. The [index](docs/lean-index.md) and [machine-readable map](formalization.yaml) include 476 further declarations checked for axiom dependencies and kernel replay.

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
