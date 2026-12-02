#!/usr/bin/env python3
"""Certify fixed-budget decoding probabilities in the common hard-threshold model."""
import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import accumulate
from math import comb, prod
import json

from sympy import ZZ
from sympy.polys.rings import ring


def compositions(total, size):
    if size == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for suffix in compositions(total-first, size-1):
            yield (first, *suffix)


def sorted_grid(total, size, minimum=0):
    if size == 1:
        if total >= minimum:
            yield (total,)
        return
    for first in range(minimum, total//size + 1):
        for suffix in sorted_grid(total-first, size-1, first):
            yield (first, *suffix)


def events(n, m, k, t):
    rows = []
    for counts in compositions(m, n):
        if sum(x >= t for x in counts) < k:
            continue
        weight = 1
        left = m
        for x in counts:
            weight *= comb(left, x)
            left -= x
        rows.append((counts, weight))
    return rows


def success_numerator(rows, rates, m, one):
    powers = [[one] for _ in rates]
    for table, rate in zip(powers, rates, strict=True):
        for _ in range(m):
            table.append(table[-1] * rate)
    return sum(weight * prod(table[j] for table, j in zip(powers, counts, strict=True))
               for counts, weight in rows)


@lru_cache(maxsize=None)
def uniform_probability(q, m, k, t):
    """Count failed words by inclusion-exclusion on deficient cells."""
    if k <= 0:
        return Fraction(1)
    if q < k or m < k*t:
        return Fraction(0)
    required_failures = q - k + 1
    failure = 0
    # restricted[l] counts length-l words in j cells, all below threshold.
    restricted = [1]
    choose_positions = [comb(m, length) for length in range(min(m, q*(t-1))+1)]
    for j in range(1, q+1):
        last = min(m, j*(t-1))
        if t == 2:
            restricted = [1]
            for length in range(1, last+1):
                restricted.append(restricted[-1]*(j-length+1))
        else:
            previous = restricted
            restricted = [sum(comb(length,h)*previous[length-h]
                              for h in range(max(0,length-len(previous)+1), min(t-1,length)+1))
                          for length in range(last+1)]
        if j < required_failures:
            continue
        # Horner's rule avoids a large integer exponentiation at every term.
        base = q-j
        words = 0
        for length, count in enumerate(restricted):
            words = words*base + choose_positions[length]*count
        words *= base**(m-last)
        sign = (-1)**(j-required_failures)
        failure += sign*comb(j-1, required_failures-1)*comb(q,j)*words
    return 1 - Fraction(failure, q**m)


def certify(n, m, k, t, denominator=None):
    if n < 1 or m < 0 or not 1 <= k <= n or t < 1:
        raise ValueError("require n>=1, m>=0, 1<=k<=n, t>=1")
    if denominator is not None and denominator < 1:
        raise ValueError("grid denominator must be positive")
    if m < k*t:
        return {"lower": "0", "upper": "0", "exact": True, "all_laws_tie": True}
    values = [uniform_probability(q, m, k, t) for q in range(1, n+1)]
    best = max(values)
    winners = [q for q, value in enumerate(values, start=1) if value == best]
    rows = events(n, m, k, t)
    algebra, *gaps = ring(",".join(f"x{i}" for i in range(n)), ZZ)
    rates = list(accumulate(gaps))
    numerator = success_numerator(rows, rates, m, algebra.one)
    total = sum(rates)**m
    # Coefficients of total are all positive; each normalized value is a
    # weighted average of the coefficient ratios for nonnegative gaps.
    upper = min(Fraction(1), max(Fraction(numerator.get(term, 0), coeff)
                                 for term, coeff in total.items()))
    result = {"equal_support_candidates": winners, "equal_support_value": str(best)}
    if best == upper:
        # A mixture of zero-gap rays can tie only if all monomials on that
        # coordinate face vanish. Pair witnesses exclude any mixed tie.
        deficit = best.numerator*total - best.denominator*numerator
        indices = [n-q for q in winners]
        pair_witnesses = {tuple(i for i, power in enumerate(term) if power)
                          for term, coeff in deficit.items() if coeff > 0}
        result["all_optimizers_uniform_on_winning_support"] = all(
            tuple(sorted((left, right))) in pair_witnesses
            for j, left in enumerate(indices) for right in indices[j+1:])
    elif denominator is not None:
        grid_best = Fraction(0)
        grid_rates = None
        for counts in sorted_grid(denominator, n):
            p = Fraction(success_numerator(rows, counts, m, 1), denominator**m)
            if grid_rates is None or p > grid_best:
                grid_best, grid_rates = p, counts
        result["best_grid_weights"] = grid_rates
        result["grid_denominator"] = denominator
        best = max(best, grid_best)
        rounding_error = Fraction(m*(m-1)*n, 8*denominator**2)
        upper = min(upper, grid_best+rounding_error)
    result.update(lower=str(best), upper=str(upper), exact=(best == upper))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("n", "m", "k", "t"):
        parser.add_argument(arg, type=int)
    parser.add_argument("--denominator", type=int, help="optional rational grid for unresolved cases")
    parser.add_argument("--equal-support", type=int, metavar="Q",
                        help="evaluate one equal-support law exactly, without a global search")
    args = parser.parse_args()
    if args.equal_support is not None:
        if not (1 <= args.k <= args.n and 1 <= args.equal_support <= args.n
                and args.t >= 1 and args.m >= 0):
            parser.error("invalid block, threshold, read budget or support size")
        probability = uniform_probability(args.equal_support, args.m, args.k, args.t)
        result = {"support": args.equal_support, "success": str(probability),
                  "success_decimal": float(probability), "failure_decimal": float(1-probability)}
    else:
        result = certify(args.n, args.m, args.k, args.t, args.denominator)
    print(json.dumps(result, indent=2))
