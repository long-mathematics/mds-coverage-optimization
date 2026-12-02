"""Integer coefficient certificates for every read budget at n=4,5,6 and k=t=2."""
from fractions import Fraction
from itertools import accumulate
from math import comb, factorial, perm

from sympy import ZZ
from sympy.polys.rings import ring


def uniform_failure(q, m):
    weight = q*sum(perm(m, j)*comb(q-1, j) for j in range(min(m, q-1)+1))
    if m <= q:
        weight -= (q-1)*perm(q, m)
    return Fraction(weight, q**m)


def elementary(rates, one):
    coefficients = [one]
    for rate in rates:
        coefficients.append(0)
        for j in range(len(coefficients)-1, 0, -1):
            coefficients[j] += rate*coefficients[j-1]
    return coefficients


def falling_powers(m, n, one):
    values = [one]
    for j in range(n-1):
        values.append(values[-1]*(m-j))
    return values


def verify(n, first_full):
    algebra, *variables = ring(",".join([f"x{i}" for i in range(n)] + ["d"]), ZZ)
    d = variables.pop()
    rates = list(accumulate(variables))
    total = sum(rates)
    outside = [elementary(rates[:i]+rates[i+1:], algebra.one) for i in range(n)]
    all_types = elementary(rates, algebra.one)
    transitions = [4, 6, 8, 11, 15][:n-1]

    for m in range(4, first_full+1):
        failure = sum(perm(m,j)*row[j]*rate**(m-j)
                      for row, rate in zip(outside,rates,strict=True)
                      for j in range(min(m,n-1)+1))
        if m <= n:
            failure -= (n-1)*factorial(m)*all_types[m]
        winning_size = 1 + sum(m >= boundary for boundary in transitions)
        target = uniform_failure(winning_size, m)
        deficit = target.denominator*failure - target.numerator*total**m
        assert min(deficit.values()) > 0
        pure_zeros = []
        for i in range(n):
            powers = tuple(m if j == i else 0 for j in range(n+1))
            if not deficit.get(powers, 0):
                pure_zeros.append(i)
        assert pure_zeros == [n-winning_size]

    m = first_full+d
    current = falling_powers(m, n, algebra.one)
    following = falling_powers(m+1, n, algebra.one)
    current_factor = sum(comb(n-1,j)*v for j,v in enumerate(current))
    next_factor = sum(comb(n-1,j)*v for j,v in enumerate(following))
    partial = 0
    summary = []
    for rate, row in reversed(list(zip(rates,outside,strict=True))):
        basis = [row[j]*rate**(n-1-j) for j in range(n)]
        now = sum(a*b for a,b in zip(current,basis,strict=True))
        after = sum(a*b for a,b in zip(following,basis,strict=True))
        partial += rate**(first_full-n+1)*(n*current_factor*rate*after-next_factor*total*now)
        smallest = min(partial.values())
        assert smallest > 0
        summary.append((len(partial), int(smallest)))
    print(f"n={n}, first full budget {first_full}, partial sums {summary}")


if __name__ == "__main__":
    for count, threshold in [(4,8), (5,11), (6,15)]:
        verify(count, threshold)
