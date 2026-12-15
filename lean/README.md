# Lean development

Lean 4.35.0 is fixed by [lean-toolchain](lean-toolchain). [lakefile.toml](lakefile.toml) pins Mathlib to [56a0058](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679). [lake-manifest.json](lake-manifest.json) records the dependency revisions.

## Entry points

- [Challenge.lean](Challenge.lean) imports Mathlib only and states three questions. Each deliberate `sorry` marks one proof obligation.
- [Solution.lean](Solution.lean) imports [CirculantEntropy.lean](CirculantEntropy.lean) and proves the same three statements using the development. It never imports the challenge.
- [comparator.json](comparator.json) names the three statements. It leaves no definition open for replacement. [audit.json](audit.json) adds 20 theorems and lists all 17 modules in build order.

The question and answer intentionally have matching names in separate environments. Import `CirculantEntropy` to use the library or `Solution` to use the paper-facing declarations. Importing both question and answer in one environment would duplicate the declarations.

## Check locally

Run `lake exe cache get` and `lake build` here. The question module produces three expected placeholder warnings. From the repository root run `python scripts/check_lean.py` to reconstruct the modules in fresh storage, compare the theorem statements and replay the exported dependencies. See the [reproduction guide](../docs/reproducibility.md) for the trust assumptions and the optional Linux command.

## Module order

| Module | Direct imports |
| --- | --- |
| [CirculantEntropy.Definitions](CirculantEntropy/Definitions.lean) | `Mathlib` |
| [CirculantEntropy.Gaussian](CirculantEntropy/Gaussian.lean) | `CirculantEntropy.Definitions` |
| [CirculantEntropy.Packing](CirculantEntropy/Packing.lean) | `CirculantEntropy.Gaussian` |
| [CirculantEntropy.SignedShift](CirculantEntropy/SignedShift.lean) | `CirculantEntropy.Packing` |
| [CirculantEntropy.Ideals](CirculantEntropy/Ideals.lean) | `CirculantEntropy.Packing` |
| [CirculantEntropy.Exceptional](CirculantEntropy/Exceptional.lean) | `CirculantEntropy.SignedShift`, `CirculantEntropy.Ideals` |
| [CirculantEntropy.Fourier](CirculantEntropy/Fourier.lean) | `CirculantEntropy.Exceptional` |
| [CirculantEntropy.Binary](CirculantEntropy/Binary.lean) | `CirculantEntropy.Definitions` |
| [CirculantEntropy.Entropy](CirculantEntropy/Entropy.lean) | `CirculantEntropy.Fourier`, `CirculantEntropy.Binary` |
| [CirculantEntropy.ConditionalEntropy](CirculantEntropy/ConditionalEntropy.lean) | `CirculantEntropy.Entropy` |
| [CirculantEntropy.PartialRows](CirculantEntropy/PartialRows.lean) | `CirculantEntropy.ConditionalEntropy` |
| [CirculantEntropy.RealProduct](CirculantEntropy/RealProduct.lean) | `CirculantEntropy.PartialRows` |
| [CirculantEntropy.Toeplitz](CirculantEntropy/Toeplitz.lean) | `CirculantEntropy.ConditionalEntropy` |
| [CirculantEntropy.EntropyTheorems](CirculantEntropy/EntropyTheorems.lean) | `CirculantEntropy.RealProduct`, `CirculantEntropy.Toeplitz` |
| [CirculantEntropy](CirculantEntropy.lean) | `CirculantEntropy.EntropyTheorems` |
| [Solution](Solution.lean) | `CirculantEntropy` |
| [Challenge](Challenge.lean) | `Mathlib` |

[Theorem map](../docs/theorem-map.md) · [Attribution](../docs/contributions.md) · [License scope](../NOTICE)
