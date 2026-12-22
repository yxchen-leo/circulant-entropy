# Verification record

Version 1.2.0 · [Manifest](manifest.json) · [SHA-256 inventory](SHA256SUMS) · [How to reproduce the checks](../docs/reproducibility.md)

| Check | Result |
| --- | --- |
| [Fresh build](lean.log) | 36 modules built from the pinned Lean and Mathlib sources with cached dependencies |
| Axiom audit | 504 declarations. None uses an axiom outside `propext`, `Quot.sound`, `Classical.choice`. 4 of these reports list no axioms |
| Independent comparison | `Lake.Check` matched the 25 selected statements and their referenced definitions |
| Kernel replay | `leanchecker --from-export` accepted the solution with all audited declarations and their dependencies |
| [Finite examples](computations.log) | The recorded output agrees with the new run |
| [Manuscript](paper.log) | Tectonic compiled the manuscript from source and again from a fresh extraction |
| [Margins](../scripts/check_pdf.py) | All 15 pages passed the one-inch check, including running heads and page numbers |

The separate `Challenge.lean` file contains 25 deliberate placeholders. The solution imports none of them. The comparison used the public Lake libraries and Lean kernel on Windows. The optional Linux comparator has its own CI output. The [theorem map](../docs/theorem-map.md) describes the relation of the formal statements to the mathematics in the paper.

Run `python scripts/verify_release.py` to check the file inventory. The manifest covers the source files, PDF and logs. The checksum list also covers the manifest and excludes itself. Checksums establish file identity. They make no claim about mathematical novelty or peer review.

## Two source archives

The release attachment `paper-source.zip` contains the TeX sources of the article. Its SHA-256 is `8e64359ee38bb6e4be0c3c4809d1f77a00fd420655744394bfed11d82cbf847b`.

Running `python scripts/package_arxiv.py --test` creates the separate combined manuscript and software archive. The resulting `CirculantEntropy-arXiv.zip` has 63 files. Its SHA-256 is `3f8ec069f596d9a09a80a266e0fbb79442ead14668103d0a6d075f90793b31f0`.
