"""Exact finite part of the all-support, threshold-two integer staircase proof.

This certificate checks only the finite range 1 <= q <= 256. The analytic
crossing bracket in notes/mds_open_question_resolutions.pdf proves the infinite tail.
No floating-point computation is used.
"""

from fractions import Fraction
from math import factorial


def expected_count(q: int, m: int) -> Fraction:
    """q P(Bin(m, 1/q) >= 2), for q >= 1 and m >= 2."""
    return Fraction(q) - Fraction((q + m - 1) * (q - 1) ** (m - 1), q ** (m - 1))


def main() -> None:
    x = Fraction(7, 4)
    exp_upper = sum(x**j / factorial(j) for j in range(9))
    exp_upper += x**9 / factorial(9) / (1 - x / 10)
    assert exp_upper < Fraction(93, 16)

    # q=1 is uniquely optimal at m=2, because A_q(2)=1/q.
    assert expected_count(1, 2) == 1
    assert expected_count(2, 2) == Fraction(1, 2)

    for q in range(2, 257):
        m = (1793282 * q + 1233652) // 1000000
        aq = expected_count(q, m)
        assert aq > expected_count(q - 1, m), (q, m, "left")
        assert aq > expected_count(q + 1, m), (q, m, "right")

    # Rational bounds used in the analytic expansion, maximized at q=256.
    q = 256
    exponent_remainder = (
        Fraction(2 * q, q - 1)
        + Fraction((5 * q + 2) * q, 2 * (q - 1) ** 2)
        + Fraction(2 * q**3, 3 * (q - 1) ** 3)
    )
    assert exponent_remainder < 6
    # e^x <= 1/(1-x), 0 <= x < 1, bounds both exponential remainders.
    small_x = Fraction(2, q) + Fraction(6, q*q)
    assert 6 + (2 + Fraction(6, q))**2 / (2 * (1-small_x)) < 9
    assert 6 / (1 - Fraction(6, q)) < 7
    assert 23 + Fraction(63, q) < 24
    assert Fraction(24, q*q) < Fraction(3, 28*q)
    print("PASS: rho bracket, 255 exact adjacent comparisons on both sides,")
    print("      q=1 endpoint, and rational analytic-error constants.")
    print("Scope: finite certificate plus analytic proof; no proof assistant.")


if __name__ == "__main__":
    main()
