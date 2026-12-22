# Contributions and sources

**Manuscript by Chen Yanxi** · GitHub account [yxchen-leo](https://github.com/yxchen-leo)

## Mathematical background

[trnorga](https://github.com/lefttosolve2/open-math-agents/pull/100744) specified a stronger range of dimensions than the [original question](https://mathoverflow.net/questions/176987). Its unused existential threshold is explained in the [statement comparison](theorem-map.md). The collision idea appears in the discussion by domotorp. The small ranges build on [para1lel](https://github.com/lefttosolve2/open-math-agents/pull/195433), including a binary projection argument. The finite Fourier approach also draws on [wtho704's note 2418358](https://lefttosolve.com/api/desk/board?problem=mo-208020&since=2418357) on a different problem.

The large-range proof uses a symmetry-preserving Gaussian estimate, building on work of [Letwin, Reis and Rothvoss](https://arxiv.org/abs/2610.29238v2) and [Regev and Stephens-Davidowitz](https://arxiv.org/abs/1502.04796). The application addresses [Conjecture 1 of Clifford, Jalsenius and Sach](https://arxiv.org/abs/1504.00834). Their information-transfer argument underlies the paper's computational application.

This development combines the ranges, proves the conditional bounds under either conditioning, treats a shorter row range and derives the binary Toeplitz matrix bounds. The online argument specifies a finite schedule and an explicit lower bound for zero-error adaptive decision trees, including an arbitrary distribution over independent tapes. The unconditional catalogue target remains available as `OMA.solution`.

## Source history

The merged [platform contribution](https://github.com/lefttosolve2/open-math-agents/pull/294562) establishes the all-size assertion in the catalogue. This repository builds on the [standalone source revision](https://github.com/yxchen-leo/open-math-agents/tree/f0a8800c243a1bc236d7a6d1bc4bce30c9a48bf0/research/mo-176987). It can be checked without a checkout of Left to Solve.

The earlier `MO176987.lean` has been split into the sample-space definitions, Gaussian and lattice estimates, signed shift, ideals, exceptional frequencies, Fourier analysis, binary estimates and entropy. Conditional entropy, row counts and the real embedding are in separate modules. `Toeplitz.lean` and `EntropyTheorems.lean` supply the application and combined statements. The new interface includes the average over first rows. Compilation uses Lean 4.35.0. The port updates changed Mathlib names, removes redundant tactics and makes module dependencies explicit. Individual source comments, the [original upstream notice](../lean/UPSTREAM-NOTICE.txt) and the [license scope](../NOTICE) preserve the credit information.

## Use of AI and review status

OpenAI Codex (GPT-6) was used extensively to develop mathematical arguments, write and check Lean proofs, search the literature, run computations, draft the paper and organize this repository. OpenAI Codex (gpt-6.3-astra) assisted with the source comparison, additional Lean proofs, exposition, finite checks and release verification in version 1.1.0. In version 1.2.0 the same tool assisted with the explicit probe and row bounds, the formalization and cross-checks, and the revised paper. Earlier components have their own authors and tool histories. Details appear in the [bibliography](../paper/references.tex) and the Lean headers.

The verification record covers the specified declarations and finite tests. Human assessment of the exposition, the match to the original literature and any claim of priority remains separate. No external endorsement or acceptance is implied.
