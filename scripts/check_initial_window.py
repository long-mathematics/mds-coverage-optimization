#!/usr/bin/env python3
"""Exact diagnostics for the analytic initial-window support theorem.

By default compare beta moments with integer generating-function coefficients.
Optionally pass --repository PATH to compare, in addition, with the repository's
independent general occupancy evaluator at the baseline revision. These finite
checks do not prove the analytic theorem.
"""
import argparse
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial
from pathlib import Path
import json
import sys


@lru_cache(maxsize=None)
def designated_word_counts(k, t, maximum):
    """Length-j words on k named letters, each appearing at least t times."""
    counts = [1] + [0] * maximum
    for active in range(1, k + 1):
        following = [0] * (maximum + 1)
        for length in range(active * t, maximum + 1):
            following[length] = sum(
                comb(length, copies) * counts[length - copies]
                for copies in range(t, length - (active - 1) * t + 1)
            )
        counts = following
    return tuple(counts)


def initial_word_probability(q, m, k, t):
    """Integer word count using disjoint recovered k-sets; requires m<(k+1)t."""
    assert k * t <= m < (k + 1) * t
    counts = designated_word_counts(k, t, (k + 1) * t - 1)
    words = comb(q, k) * sum(
        comb(m, length) * counts[length] * (q - k) ** (m - length)
        for length in range(k * t, m + 1)
    )
    return Fraction(words, q**m)


def moments_sum_beta(k, t, maximum):
    moments = [Fraction(1)] + [Fraction(0)] * maximum
    for _ in range(k):
        moments = [
            sum(comb(j, h) * moments[j - h] * Fraction(t, t + h)
                for h in range(j + 1))
            for j in range(maximum + 1)
        ]
    return moments


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", type=Path)
    args = parser.parse_args()
    reference = None
    if args.repository is not None:
        sys.path.insert(0, str(args.repository.resolve() / "scripts"))
        from fixed_read_recovery import uniform_probability
        reference = uniform_probability

    cases = ratio_cases = 0
    examples = []
    for k in range(2, 13):
        for t in range(2, 9):
            moments = moments_sum_beta(k, t, t - 1)
            previous = None
            for s in range(t):
                m = k * t + s
                values = []
                for q in range(k, 31):
                    hs = sum((-1)**j * comb(s, j) * moments[j] / q**j
                             for j in range(s + 1))
                    beta = Fraction(factorial(m) * comb(q, k),
                                    factorial(t)**k * factorial(s) * q**(k*t)) * hs
                    word = initial_word_probability(q, m, k, t)
                    assert beta == word, (k, t, s, q)
                    if reference is not None:
                        assert word == reference(q, m, k, t), (k, t, s, q)
                    values.append(word)
                    cases += 1
                winner = k + values.index(max(values))
                assert values.count(max(values)) == 1
                assert all(a < b for a, b in
                           zip(values[:winner-k], values[1:winner-k+1]))
                assert all(a > b for a, b in
                           zip(values[winner-k:], values[winner-k+1:]))
                if previous is not None:
                    assert winner >= previous[0]
                    for index in range(len(values) - 1):
                        assert values[index + 1] * previous[1][index] > (
                            values[index] * previous[1][index + 1]
                        ), (k, t, s, index + k)
                        ratio_cases += 1
                previous = (winner, values)
                if (k, t) in ((3, 2), (10, 3), (12, 8)):
                    examples.append({"k": k, "t": t, "m": m,
                                     "winning_support_capped_at_30": winner})
    result = {
        "formula_cases": cases,
        "adjacent_ratio_comparisons": ratio_cases,
        "repository_comparisons": cases if reference is not None else 0,
        "examples": examples,
        "scope": "Exact finite diagnostics; analytic proof is in the proof note.",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
