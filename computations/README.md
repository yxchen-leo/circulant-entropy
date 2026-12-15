# Exact finite examples

For every length from 2 through 8, the script enumerates all pairs of binary strings. It checks the indexing, reflection, shared-input collision probabilities and selected cropped row counts. For length 2 it obtains 11/8 bits of conditional entropy and collision probability 15/32. All counts and comparisons are exact.

Run `python scripts/check_computations.py` from the repository root. This invokes [finite.py](finite.py) with the Python standard library and compares every output line with [expected.txt](expected.txt).

These tests check finite values and conventions. The general bounds are proved in the [Lean development](../lean/README.md).
