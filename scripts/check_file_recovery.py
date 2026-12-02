"""Exact finite checks of counting and bound certificates, and diagnostic CLT comparisons."""
from fractions import Fraction
from math import ceil, erf, exp, floor, sqrt
from itertools import product
from fixed_read_recovery import certify, events, uniform_probability, success_numerator


def check_exact():
    for n, m, k, t in [(2,4,2,2),(3,7,2,1),(3,8,2,3),(4,7,3,2),(3,3,2,2)]:
        words = sum(sum(word.count(i) >= t for i in range(n)) >= k
                    for word in product(range(n), repeat=m))
        exact = Fraction(words, n**m)
        assert uniform_probability(n,m,k,t) == exact
        assert Fraction(success_numerator(events(n,m,k,t), [1]*n, m, 1), n**m) == exact
    for case, expected in [((4,9,3,2), '5691/8192'), ((5,12,3,2), '46563792/48828125')]:
        result = certify(*case)
        assert result['lower'] == result['upper'] == expected
        assert result['all_optimizers_uniform_on_winning_support']
    # The equal-support witness changes between feasible and infeasible
    # at the indicated integer budgets; compare all uniform supports.
    for k, m, q in [(80,347,100),(40,154,82)]:
        target = Fraction(99,100)
        assert uniform_probability(q,m,k,2) >= target
        assert max(uniform_probability(s,m-1,k,2) for s in range(k,101)) < target


def check_window():
    rho = 1.79328213290076
    for load in (1.2, rho, 3.0):
        for n in (80, 240):
            m = round(load*n)
            lam = m/n
            s = min(1,lam/rho)
            q = round(n*s)
            x = lam/s
            f = 1-exp(-x)*(1+x)
            variance = s*(f*(1-f) - x*(x*exp(-x))**2)
            for k in (floor(n*s*f), ceil(n*s*f-0.35*sqrt(n))):
                exact = uniform_probability(q,m,k,2)
                d = (n*s*f-k)/sqrt(n)
                approximation = (1+erf(d/sqrt(2*variance)))/2
                assert abs(float(exact)-approximation) < 0.14
    print("PASS: exact word counts, finite certificates, two 99% examples, finite window diagnostics")


if __name__ == "__main__":
    check_exact()
    check_window()
