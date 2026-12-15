# Entropy of partial circulant products and binary Toeplitz matrices

[Companion paper, v1.0.0](https://github.com/yxchen-leo/circulant-entropy/blob/9cc17599ef9cb442b0eb792d610c36c2b474cc32/output/pdf/CirculantEntropy.pdf) · [Statement map](formalization.yaml) · [Challenge](lean/Challenge.lean) · [Solution](lean/Solution.lean)

Let $X,V$ be independent uniform binary strings of length $n\ge 2$. Write $Y_s$ for $s$ consecutive cyclic correlations, with ordinary integer sums. Theorem 1.1 gives

$$
H(Y_s)\ge H(Y_s\mid V)=H(Y_s\mid X)\ge n/10
$$

in bits whenever $s\ge\lfloor 10n/\log n\rfloor$. For $\log n>250$ it suffices to take $s\ge\lfloor 15n/(2\log n)\rfloor$. These row thresholds use natural logarithms. Conditional entropy averages over the known string.

For $h\ge2$ and $n=\lfloor h\log_2 h\rfloor$, Theorem 1.2 gives a binary Toeplitz matrix of height $h$ and width $n$ with $H(MV)\ge n/150\ge h\log_2 h/300$. The first inequality holds on average over a uniform circulant first row. See the [MathOverflow question](https://mathoverflow.net/questions/176987) and [Conjecture 1 of Clifford, Jalsenius and Sach](https://arxiv.org/pdf/1504.00834#page=16).

## Scope

Lean covers [Theorems 1.1 and 1.2](lean/CirculantEntropy/EntropyTheorems.lean), the [average bound](lean/CirculantEntropy/Toeplitz.lean) and the [real matrix interpretation](lean/CirculantEntropy/RealProduct.lean). **Corollary 7.1 on online convolution has a paper proof only.** The small examples in Section 8 have separate [exact enumeration checks](https://github.com/yxchen-leo/circulant-entropy/blob/9cc17599ef9cb442b0eb792d610c36c2b474cc32/computations/finite.py).

The [Comparator configuration](lean/comparator.json) selects the following results.

- `CirculantClaim.conditional_bound`
- `CirculantClaim.matrix_exists`
- `CirculantClaim.matrix_average`

The challenge states three proof obligations. Its placeholders are intentional. The solution imports the proof modules separately. The [statement map](formalization.yaml) records the correspondence with the paper, assumptions and items outside the formal proof.

## Verification

Use Lean 4.35.0 with the checked-in Lake manifest. Run the following from the directory containing `lakefile.toml`.

```sh
lake exe cache get
lake build Solution
lake build Challenge
```

## Sources and contributions

[trnorga](https://github.com/lefttosolve2/open-math-agents/pull/100744) formalized the [original question](https://mathoverflow.net/questions/176987). The collision idea appears in the discussion by domotorp. The small ranges build on [para1lel](https://github.com/lefttosolve2/open-math-agents/pull/195433), including a binary projection argument. The finite Fourier approach also draws on wtho704's related research note 2418358.

The large-range proof uses a symmetry-preserving Gaussian estimate, building on work of [Letwin, Reis and Rothvoss](https://arxiv.org/abs/2610.29238v2) and [Regev and Stephens-Davidowitz](https://arxiv.org/abs/1502.04796). The application addresses [Conjecture 1 of Clifford, Jalsenius and Sach](https://arxiv.org/abs/1504.00834). Their information-transfer argument underlies the paper's computational application.

This development combines the ranges, proves the conditional bounds under either conditioning, treats a shorter row range and derives the binary Toeplitz matrix bounds. The original unconditional target remains available as `OMA.solution`.

The earlier `MO176987.lean` has been split into the sample-space definitions, Gaussian and lattice estimates, signed shift, ideals, exceptional frequencies, Fourier analysis, binary estimates and entropy. Conditional entropy, row counts and the real embedding are in separate modules. `Toeplitz.lean` and `EntropyTheorems.lean` supply the application and combined statements. The new interface includes the average over first rows.

See also the [earlier standalone formalization](https://github.com/yxchen-leo/open-math-agents/tree/f0a8800c243a1bc236d7a6d1bc4bce30c9a48bf0/research/mo-176987) and the [detailed attribution](https://github.com/yxchen-leo/circulant-entropy/blob/9cc17599ef9cb442b0eb792d610c36c2b474cc32/docs/contributions.md).

OpenAI Codex (GPT-6) was used extensively for mathematics, Lean code, verification, literature searches and manuscript drafting. Earlier contributions are documented in the sources and the README.

## License

The files in this snapshot are distributed under [Apache-2.0](LICENSE). See the [notice](NOTICE) and the [upstream notice](lean/UPSTREAM-NOTICE.txt). The separately linked paper is outside this distribution.
