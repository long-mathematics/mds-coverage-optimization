#!/usr/bin/env python3
"""Exact diagnostics for the fixed-read pair-conditioning proof.

This verifies the two conditional binomial derivative identities by direct
symbolic expansion, and the coefficient inequality used for the general
surplus bound by integer arithmetic. It does not prove the optimizer theorem.
"""
from math import comb
import json

import sympy as sp


def main():
    x, z = sp.symbols("x z")
    y = z - x
    cases = 0
    for t in range(2, 13):
        for length in range(t, 2*t - 1):
            polynomial = sp.expand(sum(
                comb(length, a)*x**a*y**(length-a)
                for a in range(length + 1)
                if a >= t or length-a >= t
            ))
            j = 2*t - length - 1
            expected = length*comb(length-1, t-1)*(x*y)**(length-t)*(x**j-y**j)
            assert sp.expand(sp.diff(polynomial, x) - expected) == 0
            cases += 1
        for length in range(2*t, 2*t + 9):
            polynomial = sp.expand(sum(
                comb(length, a)*x**a*y**(length-a)
                for a in range(t, length-t + 1)
            ))
            j = length - 2*t + 1
            expected = -length*comb(length-1, t-1)*(x*y)**(t-1)*(x**j-y**j)
            assert sp.expand(sp.diff(polynomial, x) - expected) == 0
            cases += 1

    coefficient_cases = 0
    for j in range(1, 129):
        for ell in range((j-1)//2 + 1):
            next_coefficient = comb(j, 2*ell+3) if 2*ell+3 <= j else 0
            assert 6*(ell+1)*next_coefficient <= (j-1)*(j-2)*comb(j, 2*ell+1)
            coefficient_cases += 1

    result = {
        "conditional_binomial_derivative_cases": cases,
        "quota_range": "2..12",
        "two_recovery_lengths": "2t..2t+8",
        "one_recovery_lengths": "t..2t-2",
        "coefficient_inequality_cases": coefficient_cases,
        "D_index_range": "1..128",
        "scope": "Exact finite diagnostics, separate from the analytic global proof.",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
