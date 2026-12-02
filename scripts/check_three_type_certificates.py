"""Exact ordered-simplex certificates for the three-type fixed-read and mean results."""
from itertools import product
from math import factorial, prod

import sympy as sp


def fixed_read_certificates():
    x, y, z, d = sp.symbols("x y z d")
    a, b, c = x, x + y, x + y + z
    total = a + b + c
    rates = [(c, a, b), (b, a, c), (a, b, c)]

    def tail(i, j, k, m):
        return i**2 + m*i*(j + k) + m*(m - 1)*j*k

    def uniform_factor(m):
        return m**2 + m + 1

    for m, (num, den, count, least) in enumerate(
            [(5, 8, 13, 3), (3, 8, 19, 5), (43, 243, 25, 200)], start=4):
        failure = sum(i**(m-2)*tail(i, j, k, m) for i, j, k in rates)
        polynomial = sp.Poly(den*failure - num*total**m, x, y, z)
        assert (len(polynomial.terms()), min(polynomial.coeffs())) == (count, least)
        if m < 6:
            assert polynomial.coeff_monomial(x**m) > 0
            assert polynomial.coeff_monomial(y**m) == 0
        else:
            assert polynomial.coeff_monomial(y**m) > 0
            assert polynomial.coeff_monomial(x**m) == 0
        assert polynomial.coeff_monomial(z**m) > 0

    m = d + 6
    expected_rows = [
        [(35,72), (35,24), (35,2), (34,1), (26,1)],
        [(35,72), (35,24), (35,2), (34,2), (26,1)],
        [(33,72), (33,24), (33,2), (32,2), (24,2)],
    ]
    partial_sum = 0
    for (i, j, k), expected in zip(rates, expected_rows, strict=True):
        partial_sum += i**4 * (3*uniform_factor(m)*i*tail(i, j, k, m+1)
                               - uniform_factor(m+1)*total*tail(i, j, k, m))
        polynomial = sp.Poly(partial_sum, x, y, z, d)
        assert polynomial.degree(d) == 4
        for power, (count, least) in enumerate(expected):
            coefficients = [v for monomial, v in polynomial.terms() if monomial[3] == power]
            assert (len(coefficients), min(coefficients)) == (count, least)


def integrated_survival_numerator(rates, shape):
    """Numerator after clearing the power of the rate sum in the Gamma integral."""
    total = sum(rates)
    degree = len(rates) * (shape - 1)
    terms = []
    for powers in product(range(shape), repeat=len(rates)):
        order = sum(powers)
        coefficient = sp.Rational(factorial(order), prod(factorial(j) for j in powers))
        monomial = prod(rate**j for rate, j in zip(rates, powers, strict=True))
        terms.append(coefficient * monomial * total**(degree-order))
    return sum(terms)


def mean_certificates():
    x, y, z = sp.symbols("x y z")
    a, b, c = [sp.Poly(v, x, y, z, domain=sp.QQ) for v in (x, x+y, x+y+z)]
    total = a + b + c
    pairs = [(a, b), (b, c), (c, a)]
    for shape, (num, den), size, least in [(2, (197, 36), 85, 64), (3, (63, 8), 241, 24)]:
        degree = 3 * (shape-1)
        denominators = [sum(pair)**(2*shape-1) for pair in pairs]
        common = prod(denominators)
        pair_sum = sum(integrated_survival_numerator(pair, shape) *
                       prod(v for j, v in enumerate(denominators) if j != i)
                       for i, pair in enumerate(pairs))
        numerator = total**(degree+1)*pair_sum - 2*common*integrated_survival_numerator((a,b,c), shape)
        gap = den*numerator - num*common*total**degree
        assert len(gap.terms()) == size and min(gap.coeffs()) == least
        if shape == 2:
            assert (gap.coeff_monomial(y**12), gap.coeff_monomial(x**10*z**2)) == (64, 271872)
            assert gap.coeff_monomial(x**12) == 0
        else:
            assert (gap.coeff_monomial(x**21), gap.coeff_monomial(y**19*z**2)) == (112508928, 55296)
            assert gap.coeff_monomial(y**21) == 0


if __name__ == "__main__":
    fixed_read_certificates()
    mean_certificates()
    print("PASS: exact three-type polynomial coefficients and equality witnesses")
