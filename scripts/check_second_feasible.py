#!/usr/bin/env python3
"""Exact diagnostic checks for the analytic m=kt+1 optimizer proof.

This script checks the arbitrary-law probability formula against a separate
occupancy dynamic program and the symbolic two-coordinate derivative identity.
These finite checks do not replace the analytic continuum proof.
"""
from fractions import Fraction
from itertools import combinations
from math import comb, factorial, prod
import json
import random

import sympy as sp


def direct_probability(weights, m, k, t):
    """Exact word-count DP, allowing k to denote k-or-more recoveries."""
    dp = {(0, 0): 1}
    for w in weights:
        following = {}
        powers = [w**j for j in range(m + 1)]
        for (reads, recovered), count in dp.items():
            for c in range(m - reads + 1):
                key = (reads + c, min(k, recovered + (c >= t)))
                following[key] = following.get(key, 0) + count * comb(reads + c, c) * powers[c]
        dp = following
    return Fraction(dp.get((m, k), 0), sum(weights)**m)


def formula_probability(weights, k, t):
    total = sum(weights)
    a = Fraction(t, t + 1)
    objective = sum(
        prod(weights[i]**t for i in chosen)
        * (total - a * sum(weights[i] for i in chosen))
        for chosen in combinations(range(len(weights)), k)
    )
    return Fraction(factorial(k*t + 1), factorial(t)**k) * objective / total**(k*t + 1)


def main():
    rng = random.Random(20261202)
    cases = 0
    for n in range(2, 9):
        for k in range(2, n + 1):
            for t in range(2, 7):
                for sample in range(3):
                    weights = [rng.randrange(0, 10) for _ in range(n)]
                    if not any(weights):
                        weights[0] = 1
                    assert direct_probability(weights, k*t + 1, k, t) == formula_probability(weights, k, t), (n, k, t, weights)
                    cases += 1

    u, z, A, B, C = sp.symbols("u z A B C")
    S = [sp.Integer(2), z]
    D = [sp.Integer(0), sp.Integer(1)]
    for j in range(2, 22):
        S.append(sp.expand(z * S[-1] - u * S[-2]))
        D.append(sp.expand(z * D[-1] - u * D[-2]))
    symbolic_cases = 0
    for t in range(2, 21):
        g = A * S[t] - B * S[t + 1] + C * u**t
        expected = t*C*u**(t-1) - (t*A-(t+1)*B*z)*D[t-1] - (t+1)*B*u*D[t-2]
        assert sp.expand(sp.diff(g, u) - expected) == 0
        positive_expansion = 2**sp.Integer(1-t) * sum(
            comb(t, ell)*z**(t-ell)*(z*z-4*u)**((ell-1)//2)
            for ell in range(1, t+1, 2)
        )
        assert sp.expand(D[t] - positive_expansion) == 0
        symbolic_cases += 1

    result = {
        "arbitrary_law_probability_formula_cases": cases,
        "symbolic_derivative_and_D_expansion_cases": symbolic_cases,
        "seed": 20261202,
        "scope": "Exact finite diagnostics; analytic global optimization proof is separate.",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
