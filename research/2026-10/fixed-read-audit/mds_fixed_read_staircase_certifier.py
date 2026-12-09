#!/usr/bin/env python3
"""Exact, finite certification of a fixed-read MDS support staircase.

Requires NumPy. Uses Python integers (NumPy dtype=object) throughout.

Given n,k,t, the bound certifies that every larger support beats every
smaller one for all m >= M. The occupancy recurrence then compares all
uniform supports exactly for kt <= m <= M, and checks pairwise single
crossings, support monotonicity, and absence of post-initial skips.

A failed check reports a counterexample; the program does not assume a
universal staircase theorem.
"""

from argparse import ArgumentParser
from math import comb
import numpy as np


def tail_bound_holds(m: int, small: int, large: int, k: int, t: int) -> bool:
    """Sufficient exact inequality for V_large(m)>V_small(m)."""
    s = large - k + 1
    a = s * (t - 1)
    polynomial = sum(comb(m, j) * s**j * (k - 1)**(a - j)
                     for j in range(min(m, a) + 1))
    return (comb(large, k - 1) * small**m * polynomial
            < large**m * (k - 1)**a)


def pair_cutoff(small: int, large: int, k: int, t: int) -> int:
    """All m>=returned cutoff have V_large(m)>V_small(m)."""
    a = (large - k + 1) * (t - 1)
    lo = max(k*t, (large*a)//(large-small))
    while (lo + 1) * (large - small) <= large * a:
        lo += 1
    hi = lo
    while not tail_bound_holds(hi, small, large, k, t):
        hi = 2*hi + 1
    while lo < hi:
        mid = (lo + hi)//2
        if tail_bound_holds(mid, small, large, k, t):
            hi = mid
        else:
            lo = mid+1
    return lo


def success_counts(q: int, k: int, t: int, max_m: int) -> list[int]:
    """Return #q-ary words of length m containing >=k symbols >=t times."""
    shape = (q + 1,) * t
    grid = np.indices(shape, dtype=int)
    remaining = q - grid.sum(axis=0)
    recovered = np.maximum(remaining, 0)
    mask = remaining >= k
    states = np.zeros(shape, dtype=object)
    states[(q,) + (0,)*(t-1)] = 1
    results = []
    for m in range(max_m + 1):
        results.append(int(states[mask].sum()))
        if m == max_m:
            break
        nxt = states * recovered
        for j in range(t):
            src = [slice(None)]*t
            dst = [slice(None)]*t
            src[j] = slice(1, None)
            dst[j] = slice(None, -1)
            if j < t-1:
                src[j+1] = slice(None, -1)
                dst[j+1] = slice(1, None)
            src, dst = tuple(src), tuple(dst)
            nxt[dst] += states[src]*grid[j][src]
        states = nxt
    return results


def cmp_values(counts: dict[int, list[int]], small: int, large: int,
               m: int) -> int:
    """Sign(V_large(m)-V_small(m)) by integer cross multiplication."""
    a = counts[large][m] * small**m
    b = counts[small][m] * large**m
    return (a > b) - (a < b)


def certify(n: int, k: int, t: int) -> None:
    assert 2 <= k <= n and t >= 2
    pairs = [(q, Q) for q in range(k, n) for Q in range(q + 1, n + 1)]
    cutoffs = {(q, Q): pair_cutoff(q, Q, k, t) for q, Q in pairs}
    M = max(cutoffs.values(), default=k*t)
    print(f'n={n}, k={k}, t={t}; all-pairs terminal cutoff M={M}')
    print('Computing exact occupancy word counts ...', flush=True)
    counts = {q: success_counts(q, k, t, M) for q in range(k, n+1)}
    phases = []
    ties = []
    bests = []
    for m in range(k*t, M+1):
        best = k
        same = [k]
        for q in range(k+1, n+1):
            diff = cmp_values(counts, best, q, m)
            if diff > 0:
                best = q
                same = [q]
            elif diff == 0:
                same.append(q)
        bests.append(best)
        if not phases or phases[-1][1] != best:
            phases.append((m, best))
        if len(same)>1:
            ties.append((m, same))
    bad_pairs = []
    for q, Q in pairs:
        previous_sign = 0
        changes = []
        for m in range(k*t, M+1):
            sign = cmp_values(counts, q, Q, m)
            if sign != 0:
                if previous_sign and sign != previous_sign:
                    changes.append((m, previous_sign, sign))
                previous_sign = sign
        if len(changes)>1 or any(x[1] > x[2] for x in changes):
            bad_pairs.append((q, Q, changes))
    decreases = [(k*t+i, a, b) for i, (a,b) in
                 enumerate(zip(bests, bests[1:]), start=1) if b < a]
    skips = [(k*t+i, a, b) for i, (a,b) in
             enumerate(zip(bests, bests[1:]), start=1) if b > a+1]
    print('Optimizer changes (first read count, support):', phases)
    print('All-maximizer ties:', ties[:12], '(total:', len(ties), ')')
    print('Pairwise single-crossing violations:', bad_pairs[:5],
          '(total:', len(bad_pairs), ')')
    print('Decreases:', decreases[:5], '(total:', len(decreases), ')')
    print('Post-initial skips:', skips[:5], '(total:', len(skips), ')')
    print('For m>=M, every larger support beats every smaller support'
          ' by an exact analytic tail inequality.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--n', type=int, required=True)
    parser.add_argument('--k', type=int, required=True)
    parser.add_argument('--t', type=int, required=True)
    args = parser.parse_args()
    certify(args.n, args.k, args.t)
