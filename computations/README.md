# Exact finite examples

For every length from 2 through 8, the script enumerates all pairs of binary strings. It checks the indexing, reflection, shared-input collision probabilities and selected cropped row counts. For length 2 it obtains 11/8 bits of conditional entropy and collision probability 15/32. All counts and comparisons are exact.

Run `python scripts/check_computations.py` from the repository root. This invokes [finite.py](finite.py) with the Python standard library and compares every output line with [expected.txt](expected.txt).

The scalar checks verify the binomial moment by raising to the twentieth power. They use exact rational Taylor polynomial bounds for the exponential, along with elementary inequalities for Sections 2, 5 and 6.

A window of length 64 tests the common vector at heights 2 and 4, with widths 2 and 8 and gaps 1 and 6. One pattern is fixed outside the first interval. For each of 32 starting times the test varies every bit of the first interval over all possible words, giving 8,320 trials. It checks that the change in later outputs equals the specified Toeplitz product. This small example tests positions and offsets only. The size schedule for large inputs and the probe lower bound are in Section 7.

These tests check finite values and conventions. The general bounds are proved in the [Lean development](../lean/README.md).
