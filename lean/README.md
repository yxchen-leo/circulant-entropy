# Lean development

Lean 4.35.0 is fixed by [lean-toolchain](lean-toolchain). [lakefile.toml](lakefile.toml) pins Mathlib to [56a0058](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679). [lake-manifest.json](lake-manifest.json) records the dependency revisions.

## Entry points

* [Challenge](Challenge.lean) imports only Mathlib. Each of its 25 placeholders specifies an independent statement in the [configuration](comparator.json).
* [Solution](Solution.lean) proves the 25 results in a separate environment. Import [CirculantEntropy](CirculantEntropy.lean) for just the underlying modules. Both interfaces use the same names and cannot be imported together.
* [Audit](Audit.lean) reports axiom dependencies for every comparison and 479 additional declarations in the [inventory](audit.json).

## Source questions

Read [Definitions](CirculantEntropy/Definitions.lean) for the original catalogue binder and [SourceComparison](CirculantEntropy/SourceComparison.lean) for the proof that the unused threshold can be removed. [PartialRows](CirculantEntropy/PartialRows.lean) proves the cutoff and [RealProduct](CirculantEntropy/RealProduct.lean) gives the embedding. The [theorem map](../docs/theorem-map.md) distinguishes Theorems 1.1 and 1.2 from the catalogue result and explains the scope of the [common vector](CirculantEntropy/Online.lean) and [two-bit calculation](CirculantEntropy/TwoBits.lean).

## Online convolution

The independent theorem `CirculantClaim.online` chooses a binary vector using only the stream length. A random tape specifies initial memory and a finite adaptive tree for each time and incoming bit. Persistent state fits in the cells. Each input must be answered correctly almost surely and its cost must be measurable up to null sets. Expected costs may be infinite.

[ProbePlan](CirculantEntropy/ProbePlan.lean) counts every probe along a branch. Counting distinct addresses within one update first gives a lower bound on this cost. [ProbeLog](CirculantEntropy/ProbeLog.lean) gives that lower bound for the uniform input distribution. [ProbeRandom](CirculantEntropy/ProbeRandom.lean) produces a single input witnessing the expected bound. The last part of [Solution](Solution.lean) identifies this count with the decision tree interpreter in the independent statement.

## Check locally

In this directory run the following commands.

```sh
lake exe cache get
lake build
```

The question has 25 deliberate placeholder warnings. For fresh builds, portable comparison and replay, run `python scripts/check_lean.py` from the repository root. See the [reproduction guide](../docs/reproducibility.md) for the assumptions on cached dependencies and the additional Linux check.

## Modules in build order

| Module | Direct imports |
| --- | --- |
| [Challenge](Challenge.lean) | `Mathlib` |
| [CirculantEntropy.Definitions](CirculantEntropy/Definitions.lean) | `Mathlib` |
| [CirculantEntropy.Binary](CirculantEntropy/Binary.lean) | `CirculantEntropy.Definitions` |
| [CirculantEntropy.Gaussian](CirculantEntropy/Gaussian.lean) | `CirculantEntropy.Definitions` |
| [CirculantEntropy.Packing](CirculantEntropy/Packing.lean) | `CirculantEntropy.Gaussian` |
| [CirculantEntropy.Ideals](CirculantEntropy/Ideals.lean) | `CirculantEntropy.Packing` |
| [CirculantEntropy.SignedShift](CirculantEntropy/SignedShift.lean) | `CirculantEntropy.Packing` |
| [CirculantEntropy.Exceptional](CirculantEntropy/Exceptional.lean) | `CirculantEntropy.SignedShift`, `CirculantEntropy.Ideals` |
| [CirculantEntropy.Fourier](CirculantEntropy/Fourier.lean) | `CirculantEntropy.Exceptional` |
| [CirculantEntropy.Entropy](CirculantEntropy/Entropy.lean) | `CirculantEntropy.Fourier`, `CirculantEntropy.Binary` |
| [CirculantEntropy.ConditionalEntropy](CirculantEntropy/ConditionalEntropy.lean) | `CirculantEntropy.Entropy` |
| [CirculantEntropy.PartialRows](CirculantEntropy/PartialRows.lean) | `CirculantEntropy.ConditionalEntropy` |
| [CirculantEntropy.Toeplitz](CirculantEntropy/Toeplitz.lean) | `CirculantEntropy.ConditionalEntropy` |
| [CirculantEntropy.RealProduct](CirculantEntropy/RealProduct.lean) | `CirculantEntropy.PartialRows` |
| [CirculantEntropy.EntropyTheorems](CirculantEntropy/EntropyTheorems.lean) | `CirculantEntropy.RealProduct`, `CirculantEntropy.Toeplitz` |
| [CirculantEntropy.SourceComparison](CirculantEntropy/SourceComparison.lean) | `CirculantEntropy.EntropyTheorems` |
| [CirculantEntropy.Online](CirculantEntropy/Online.lean) | `CirculantEntropy.SourceComparison` |
| [CirculantEntropy.TwoBits](CirculantEntropy/TwoBits.lean) | `CirculantEntropy.SourceComparison` |
| [CirculantEntropy.ProbeMessage](CirculantEntropy/ProbeMessage.lean) | `CirculantEntropy.Online` |
| [CirculantEntropy.ProbeModel](CirculantEntropy/ProbeModel.lean) | `CirculantEntropy.ProbeMessage` |
| [CirculantEntropy.ProbeInput](CirculantEntropy/ProbeInput.lean) | `CirculantEntropy.ProbeModel` |
| [CirculantEntropy.ProbeLower](CirculantEntropy/ProbeLower.lean) | `CirculantEntropy.ProbeInput` |
| [CirculantEntropy.ProbeCount](CirculantEntropy/ProbeCount.lean) | `CirculantEntropy.ProbeLower` |
| [CirculantEntropy.ProbeWeight](CirculantEntropy/ProbeWeight.lean) | `CirculantEntropy.ProbeCount` |
| [CirculantEntropy.ProbeUpper](CirculantEntropy/ProbeUpper.lean) | `CirculantEntropy.ProbeWeight` |
| [CirculantEntropy.ProbeMean](CirculantEntropy/ProbeMean.lean) | `CirculantEntropy.ProbeUpper` |
| [CirculantEntropy.ProbeSchedule](CirculantEntropy/ProbeSchedule.lean) | `CirculantEntropy.ProbeMean` |
| [CirculantEntropy.ProbeUniform](CirculantEntropy/ProbeUniform.lean) | `CirculantEntropy.ProbeSchedule` |
| [CirculantEntropy.ProbeLog](CirculantEntropy/ProbeLog.lean) | `CirculantEntropy.ProbeUniform` |
| [CirculantEntropy.ProbePlan](CirculantEntropy/ProbePlan.lean) | `CirculantEntropy.ProbeLog` |
| [CirculantEntropy.ProbeRandom](CirculantEntropy/ProbeRandom.lean) | `CirculantEntropy.ProbePlan` |
| [CirculantEntropy.ProbeRows](CirculantEntropy/ProbeRows.lean) | `CirculantEntropy.ConditionalEntropy` |
| [CirculantEntropy.BlockCount](CirculantEntropy/BlockCount.lean) | `CirculantEntropy.ConditionalEntropy` |
| [CirculantEntropy](CirculantEntropy.lean) | `CirculantEntropy.Online`, `CirculantEntropy.TwoBits`, `CirculantEntropy.ProbeRandom`, `CirculantEntropy.ProbeRows`, `CirculantEntropy.BlockCount` |
| [Solution](Solution.lean) | `CirculantEntropy` |
| [Audit](Audit.lean) | `Solution` |
