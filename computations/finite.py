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



def constants():
    from math import comb, factorial
    need(comb(22, 11) == 705432 and 705432**20 < 2**389, "Fourier moment")
    # The final comparison in Section 2 is affine in q, with n <= 25q+24.
    def slack(q):
        return 999*(51*(q+15) - 1200) - 2000*(25*q+24)
    need(0 < slack(1200) < slack(1201), "Finite range")
    # A lower bound on the exponential from its Taylor polynomial.
    def lower(x):
        return sum(Fraction(x**j, factorial(j)) for j in range(31))
    need(lower(Fraction(347, 500)) > 2, "log 2 < 0.694")
    need(lower(8) > Fraction(88*250, 15), "Logarithm at 250")
    need(Fraction(1, 250) < Fraction(4, 125), "Logarithm from 250 onwards")
    need(Fraction(103, 250)*Fraction(15, 88) > Fraction(7, 100), "Large range")
    need(lower(18) > 2**16, "Exceptional estimate")
    print("PASS exact scalar checks for Sections 2, 5 and 6")


def test_window():
    # Two separated scales chosen to test the indexing in a small window.
    length = 64
    window = [None]*length
    blocks = []
    previous = 0
    for e, gap in ((1, 1), (2, 6)):
        h = 2**e
        a = h*e
        need(previous < gap and a+gap+h < length//2, "Gap or size")
        previous = a+gap+h
        row = tuple(int(j % 3 == 0) for j in range(a))
        M = matrix(row, h)
        inputs = list(product((0, 1), repeat=a))
        counts = Counter(mv(M, v) for v in inputs)
        rate = Fraction(collision(counts), len(inputs)**2)
        need((2**a)*rate**150 <= 1, "Entropy of chosen block")
        for i, r in enumerate(M):
            for j, entry in enumerate(r):
                u = length-1-a-gap-i+j
                need(0 <= u < length and window[u] in (None, entry), "Inconsistent position")
                window[u] = entry
        blocks.append((a, gap, h, M, inputs))
    F = tuple(int(bool(x)) for x in window)

    def report(stream, t):
        return sum(x*F[length-1-t+j] for j, x in enumerate(stream[:t+1]))

    tested = 0
    for a, gap, h, M, inputs in blocks:
        for t in range(length//2):
            stream = [int(j % 5 < 2) for j in range(length)]
            stream[t:t+a] = [0]*a
            times = range(t+a+gap, t+a+gap+h)
            offset = [report(stream, k) for k in times]
            for v in inputs:
                stream[t:t+a] = v
                delta = tuple(report(stream, k)-c for k, c in zip(times, offset))
                need(delta == mv(M, v), "Window orientation")
                tested += 1
    need(tested == 8320, "Window test count")
    print("N=64 heights=2,4 starts=32 window tests=", tested)


if __name__ == "__main__":
    constants()
    test_window()
    for n in range(2,9):
        check(n)
    print("PASS small-size distribution tests")
