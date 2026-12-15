"""Small-size tests of the paper's indexing and entropy conventions.

Only standard-library integer and rational arithmetic is used. The test does
not claim to prove the general results. For 2 <= n <= 8 the prescribed list
of correlations includes repeated full periods, so one period suffices.
"""
from collections import Counter
from fractions import Fraction
from itertools import product


def need(value, what):
    if not value:
        raise ArithmeticError(what)


def reflect(x):
    return (x[0], *x[:0:-1])


def matrix(x, h):
    n = len(x)
    return tuple(tuple(x[(j-i) % n] for j in range(n)) for i in range(h))


def mv(m, v):
    return tuple(sum(a*b for a, b in zip(row,v)) for row in m)


def correlations(x, v):
    n = len(x)
    return tuple(sum(a*v[(j+i) % n] for j,a in enumerate(x)) for i in range(n))


def collision(counts):
    return sum(c*c for c in counts.values())


def exact_bits(counter):
    n = sum(counter.values())
    def lg_power_two(k):
        need(k > 0 and k & (k-1) == 0, "Non-dyadic logarithm")
        return k.bit_length()-1
    return lg_power_two(n) - Fraction(sum(c*lg_power_two(c) for c in counter.values()), n)


def check(n):
    strings = list(product((0,1), repeat=n))
    N = len(strings)
    left = 0
    right = [Counter() for _ in strings]
    heights = [h for h in (2,3,4) if (h**h).bit_length()-1 == n]
    per_height = {h:0 for h in heights}
    info = Fraction(0)
    for x in strings:
        m = matrix(x,n)
        need(all(m[i][j] == m[i-1][j-1] for i in range(1,n) for j in range(1,n)),
             "Nonconstant diagonal")
        by_x = Counter()
        cropped = {h: Counter() for h in heights}
        for index, v in enumerate(strings):
            y = correlations(x,v)
            need(y == mv(m,v) == correlations(reflect(v),reflect(x)), "Index error")
            by_x[y] += 1
            right[index][y] += 1
            for h in heights:
                cropped[h][y[:h]] += 1
        left += collision(by_x)
        if n == 2:
            info += exact_bits(by_x) / N
        for h in heights:
            per_height[h] += collision(cropped[h])
    need(sum(collision(c) for c in right) == left, "Asymmetric conditional collision")
    rate = Fraction(left,N**3)
    need((2**n) * rate**10 <= 1, "Insufficient collision bound")
    if n == 2:
        need(info == Fraction(11,8) and rate == Fraction(15,32), "Wrong worked example")
        print("n=2 exact conditional entropy", info, "bits")
    print("n=", n, "pairs=", N*N, "shared-input collision=", rate)
    for h in heights:
        rate_h = Fraction(per_height[h],N**3)
        need((2**n) * rate_h**150 <= 1, "Toeplitz test failed")
        print("h=", h, "width=", n, "shared-row collision=", rate_h)


if __name__ == "__main__":
    for n in range(2,9):
        check(n)
    print("PASS small-size distribution tests")
