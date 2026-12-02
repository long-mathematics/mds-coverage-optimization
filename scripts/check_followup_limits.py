"""Finite diagnostics for fixed-read support crossings and unequal-quota asymptotics."""
from fractions import Fraction
from math import comb
import mpmath as mp


def adjacent_sign(q, m, t):
    """Exact sign of A_(q+1)(m) - A_q(m), using the short failure tails."""
    def scaled_value(s):
        missed = sum(comb(m, j) * (s-1)**(m-j) for j in range(t))
        return Fraction(s**m - missed, s**(m-1))
    delta = scaled_value(q+1) - scaled_value(q)
    return (delta > 0) - (delta < 0)


def integer_phases(t, count):
    """Find the first strict win after each adjacent crossing by exact bisection."""
    previous = t
    for q in range(1, count+1):
        low, high = previous - 1, max(previous+1, 2*q*t)
        while adjacent_sign(q, high, t) <= 0:
            high *= 2
        while low + 1 < high:
            mid = (low + high) // 2
            if adjacent_sign(q, mid, t) > 0:
                high = mid
            else:
                low = mid
        # At 'previous' q strictly beats its predecessor; the next support
        # must also be strictly worse for this to witness a unique winner.
        assert adjacent_sign(q, previous, t) < 0, (t, q, previous)
        previous = high


def limiting_crossings(t):
    def moment(r, j):
        return mp.quad(lambda u: u**(t-1)*(1-u)**j*mp.exp(r*(1-u)), [0, 1])
    rho = mp.findroot(lambda r: moment(r, 0)-1, (t-1, 2*t))
    shift = t - rho/2 + rho*moment(rho, 2)/(2*moment(rho, 1))
    residuals = []
    for q in (25, 100, 400):
        def value(s, m):
            return s*mp.betainc(t, m-t+1, 0, mp.mpf(1)/s, regularized=True)
        guess = rho*q + shift
        root = mp.findroot(lambda m: value(q+1, m)-value(q, m), (guess-1, guess+1))
        residuals.append(abs(root-guess))
    assert residuals[2] < residuals[1] < residuals[0] < mp.mpf('0.1')


def unequal_quota_check():
    # Two required types, of quotas 2 and 5. Equating the two derivatives
    # of the binomial tails gives this independent exact optimal odds formula.
    a, b = 1, 4
    previous_error = mp.inf
    for m in (100, 1000, 10000):
        odds = (mp.mpf(comb(m-1, a))/comb(m-1, b))**(mp.mpf(1)/(m-1-a-b))
        exact = odds/(1+odds)
        approximation = mp.mpf('0.5') + ((a-b)*mp.log(m) + mp.loggamma(b+1)-mp.loggamma(a+1))/(4*m)
        error = abs(exact-approximation)
        assert error < previous_error
        assert error < 10*mp.log(m)**2/m**2
        previous_error = error


if __name__ == "__main__":
    mp.mp.dps = 40
    for threshold in range(2, 9):
        integer_phases(threshold, 80)
    for threshold in (2, 3, 4):
        limiting_crossings(threshold)
    unequal_quota_check()
    print("PASS: integer witnesses through support 80 for thresholds 2–8; finite crossing and quota limits")
