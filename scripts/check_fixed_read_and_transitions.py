"""Exact small fixed-read examples and finite large-support diagnostics."""
from fractions import Fraction
from itertools import combinations
from math import comb, factorial, prod
import json

import mpmath as mp


def counts(total, size):
    if size == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in counts(total - first, size - 1):
            yield (first, *rest)


def cloud_value(p, reads, threshold):
    return sum(comb(reads, j) * x**j * (1 - x)**(reads - j)
               for x in p for j in range(threshold, reads + 1))


def grid_checks():
    laws = [tuple(Fraction(x, 12) for x in row) for row in counts(12, 3)]
    uniform = [tuple([Fraction(1, q)] * q + [0] * (3 - q)) for q in range(1, 4)]
    for m in range(13):
        for t in range(1, 5):
            optimum = max(cloud_value(p, m, t) for p in uniform)
            for p in laws:
                actual = cloud_value(p, m, t)
                support = sum(x > 0 for x in p)
                if m < t or m == t == 1:
                    wins = True
                elif t >= 2 and m < 2*t:
                    wins = support*(t-1) < m
                else:
                    wins = p.count(Fraction(1, support)) == support and cloud_value(uniform[support-1], m, t) == optimum
                assert actual <= optimum and (actual == optimum) == wins
    for t in (2, 3):
        for k in (1, 2, 3):
            m = k*t
            factor = Fraction(factorial(m), factorial(t)**k)
            best = factor * max(Fraction(comb(q, k), q**m) for q in range(k, 4))
            for p in laws:
                exact = sum(factor * prod(row)**t for row in combinations(p, k))
                assert exact <= best
    return len(laws)


def log_failure(q, d, shape, budget):
    x = budget / q
    u = mp.gammainc(shape, x, mp.inf, regularized=True)
    # Factor out the power shared by all terms to retain the extreme tail.
    reduced = sum(comb(q, j) * (1-u)**j * u**(d-j) for j in range(d+1))
    return (q-d)*mp.log(u) + mp.log(reduced)


def transition_check(q, k, shape):
    d, a = k-1, shape-1
    def difference(w):
        budget = q*(q+1)*w
        return log_failure(q+1, d, shape, budget) - log_failure(q, d, shape, budget)
    scale = a*mp.log(q)/d
    low, high = scale/3, 3*scale
    assert difference(low) > 0 > difference(high)
    for _ in range(70):
        mid = (low+high)/2
        if difference(mid) > 0:
            low = mid
        else:
            high = mid
    w = (low+high)/2
    predicted = (a*(mp.log(q)+mp.log(mp.log(q))+mp.log(a/d)-1)-mp.loggamma(shape))/d
    return {'q': q, 'k': k, 'shape': str(shape), 'scaled_crossing': float(w),
            'asymptotic_residual': float(w-predicted)}


if __name__ == '__main__':
    mp.mp.dps = 50
    rows = [transition_check(q,k,shape) for k,shape in [(2,mp.mpf(2)),(3,mp.mpf('2.5'))]
            for q in (1000, 10000, 100000)]
    print(json.dumps({'laws_per_grid': grid_checks(), 'finite_transition_checks': rows}, indent=2))
