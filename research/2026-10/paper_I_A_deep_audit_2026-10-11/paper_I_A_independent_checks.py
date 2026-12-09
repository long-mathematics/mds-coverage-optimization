#!/usr/bin/env python3
"""Independent finite diagnostics for Paper I-A.

These checks do not prove any continuum inequality or optimizer theorem.
They independently verify exact algebraic identities and stress selected
finite parameter grids for commit 471e88fbf383095f79b5884717b20c676a3fd18b.
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.optimize import brentq
from scipy.special import gammainc, gammaincc, gammaln


COMMIT = "471e88fbf383095f79b5884717b20c676a3fd18b"
SEED = 20261011


def pb_probs(parameters):
    values = np.array([1.0])
    for p in parameters:
        values = np.convolve(values, [1.0-p, p])
    return values


def pb_tail(parameters, k):
    return float(pb_probs(parameters)[k:].sum())


def sanitize(value):
    if isinstance(value, dict):
        return {str(k): sanitize(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [sanitize(v) for v in value]
    if isinstance(value, (np.floating, np.integer)):
        return value.item()
    if isinstance(value, mp.mpf):
        return mp.nstr(value, 40)
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return str(value)


def symbolic_checks():
    z, m = sp.symbols("z m", positive=True)
    eta, zeta = sp.symbols("eta zeta", positive=True)
    h = z-m+1
    A = eta**2+h*eta-m
    B = -zeta**2+h*zeta+m
    W = eta*zeta
    Delta = zeta-eta

    checks = {}
    checks["riccati_to_W"] = sp.simplify(
        A*zeta+eta*B-(2*h*W-(W+m)*Delta)
    ) == 0
    checks["riccati_to_Delta"] = sp.simplify(
        B-A-(-Delta**2-2*W+h*Delta+2*m)
    ) == 0

    Ws = sp.symbols("W", positive=True)
    Dcrit = 2*h*Ws/(Ws+m)
    zDcrit = -Dcrit**2-2*Ws+h*Dcrit+2*m
    lhs = sp.simplify((2*z*Ws-(Ws+m)*zDcrit)/(2*Ws))
    rhs = z-(m**2/Ws-Ws)-(m-Ws)/(m+Ws)*h**2
    checks["critical_second_derivative"] = sp.simplify(lhs-rhs) == 0

    checks["L2_log_derivative"] = sp.simplify(
        A/eta-B/zeta+zeta+eta-(eta+zeta)*(2-m/(eta*zeta))
    ) == 0

    u, F, g, alpha, up = sp.symbols("u F g alpha up")
    N = u*(1-alpha*F)+alpha*g
    Nprime = (
        sp.diff(N, u)*up
        + sp.diff(N, F)*g
        + sp.diff(N, g)*(u*g)
    )
    checks["marginal_N_cancellation"] = (
        sp.simplify(Nprime-up*(1-alpha*F)) == 0
    )

    a0, b0, c0, t = sp.symbols("a0 b0 c0 t")
    beta = a0+t*(b0-a0)
    gamma = b0+t*(c0-b0)
    checks["shadow_derivative"] = sp.simplify(
        sp.diff(1-gamma/beta, t)
        -(b0**2-a0*c0)/beta**2
    ) == 0

    Px, Py, Qx, Qy = sp.symbols("Px Py Qx Qy", positive=True)
    S = (Px-Py)/(Qy-Qx)
    U, V = Px/Py, Qx/Qy
    checks["stationary_ratio_identity"] = (
        sp.simplify((U-1)/(1-V)-S*Qy/Py) == 0
    )

    q, k = sp.symbols("q k", integer=True, positive=True)
    checks["tau1_activation_ratio"] = sp.simplify(
        sp.binomial(q, k-1)/sp.binomial(q-1, k-1)
        - q/(q-k+1)
    ) == 0
    return checks


def eta_zeta(m, z):
    m, z = mp.mpf(m), mp.mpf(z)
    shape = m+1
    upper = mp.gammainc(shape, z, mp.inf)
    lower = mp.gammainc(shape, 0, z)
    common = mp.e**z/z**m
    P, Q = upper*common, lower*common
    return m-z+z/P, z-m+z/Q


def mixed_tail_stress(rng):
    mp.mp.dps = 70
    minimum, maximum = mp.inf, -mp.inf
    argmin = argmax = None
    failures = 0
    for _ in range(3000):
        m = mp.power(10, rng.uniform(-5, 4))
        z = mp.power(10, rng.uniform(-7, 5))
        eta, zeta = eta_zeta(m, z)
        ratio = eta*zeta/m
        if ratio < minimum:
            minimum, argmin = ratio, (m, z)
        if ratio > maximum:
            maximum, argmax = ratio, (m, z)
        if not (ratio > mp.mpf("0.6") and ratio < 1):
            failures += 1
    return {
        "samples": 3000,
        "failures": failures,
        "minimum_eta_zeta_over_m": minimum,
        "minimum_at_m_z": argmin,
        "maximum_eta_zeta_over_m": maximum,
        "maximum_at_m_z": argmax,
    }


def gamma_F_g(m, x):
    shape = m+1
    F = mp.gammainc(shape, 0, x)/mp.gamma(shape)
    g = x**m*mp.e**(-x)/mp.gamma(shape)
    return F, g


def N_alpha(m, alpha, x):
    F, g = gamma_F_g(m, x)
    return (m/x-1)*(1-alpha*F)+alpha*g


def peak(m, alpha):
    m, alpha = mp.mpf(m), mp.mpf(alpha)
    lo = mp.mpf("1e-25")*max(1, m)
    hi = max(mp.mpf(1), m+1)
    while N_alpha(m, alpha, hi) > 0:
        hi *= 2
    for _ in range(250):
        mid = (lo+hi)/2
        if N_alpha(m, alpha, mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def marginal_peak_stress():
    alphas = [-100, -5, -1, -.1, 0, .1, .5, .9, .99]
    failures = 0
    max_mid_error = mp.mpf(0)
    m_values = [
        mp.mpf(".001"), mp.mpf(".01"), mp.mpf(".1"), mp.mpf(".5"),
        mp.mpf(1), mp.mpf(2), mp.mpf(5), mp.mpf(20), mp.mpf(100),
    ]
    for m in m_values:
        roots = [peak(m, a) for a in alphas]
        if not all(roots[i] < roots[i+1] for i in range(len(roots)-1)):
            failures += 1
        max_mid_error = max(max_mid_error, abs(roots[4]-m))
        condition = (
            all(roots[i] < m for i in range(4))
            and abs(roots[4]-m) < mp.mpf("1e-60")*max(1, m)
            and all(roots[i] > m for i in range(5, len(roots)))
        )
        if not condition:
            failures += 1
    return {
        "m_values": len(m_values),
        "alpha_values_each": len(alphas),
        "failures": failures,
        "maximum_absolute_root_error_at_alpha_zero": max_mid_error,
    }


def shadow_stress(rng):
    failures = 0
    checks = 0
    minimum = math.inf
    for nvar in range(11):
        for _ in range(500):
            masses = pb_probs(rng.random(nvar))
            def get(j):
                return float(masses[j]) if 0 <= j < len(masses) else 0.0
            for k in range(-1, nvar+4):
                numerator = get(k-2)**2-get(k-1)*get(k-3)
                checks += 1
                minimum = min(minimum, numerator)
                if numerator < -2e-14:
                    failures += 1
    return {
        "checks": checks,
        "failures": failures,
        "minimum_numerator": minimum,
    }


def gamma_pq_elasticities(tau, x):
    m = tau-1
    F = gammainc(tau, x)
    survival = gammaincc(tau, x)
    g = np.exp(m*np.log(x)-x-gammaln(tau))
    P, Q = survival/g, F/g
    return P, Q, m-x+x/P, x-m+x/Q


def K_value(q, k, tau, x, y):
    a, b = (q-k)/(q-1), (k-1)/(q-1)
    Px, Qx, _, _ = gamma_pq_elasticities(tau, x)
    Py, Qy, _, _ = gamma_pq_elasticities(tau, y)
    return a*Px/Py+b*Qx/Qy-1


def one_small_stress():
    roots_checked = failures = 0
    largest_Kx, smallest_Ky = -math.inf, math.inf
    for tau in [1.01, 1.05, 1.2, 1.5, 2, 5, 20]:
        for q in range(3, 10):
            for k in range(2, q):
                a, b = (q-k)/(q-1), (k-1)/(q-1)
                for y in np.logspace(-2, 2, 25):
                    xs = np.geomspace(max(1e-9, y*1e-7), y*(1-1e-7), 100)
                    values = [K_value(q, k, tau, x, y) for x in xs]
                    bracket = None
                    for i in range(len(xs)-1):
                        if (
                            np.isfinite(values[i])
                            and np.isfinite(values[i+1])
                            and values[i]*values[i+1] < 0
                        ):
                            bracket = (xs[i], xs[i+1])
                            break
                    if bracket is None:
                        continue
                    x = brentq(
                        lambda value: K_value(q, k, tau, value, y),
                        *bracket,
                    )
                    Px, Qx, etax, zetax = gamma_pq_elasticities(tau, x)
                    Py, Qy, etay, zetay = gamma_pq_elasticities(tau, y)
                    U, V = Px/Py, Qx/Qy
                    Kx = (-a*U*etax+b*V*zetax)/x
                    Ky = (a*U*etay-b*V*zetay)/y
                    roots_checked += 1
                    largest_Kx = max(largest_Kx, Kx)
                    smallest_Ky = min(smallest_Ky, Ky)
                    if not (Kx < 0 < Ky):
                        failures += 1
    return {
        "roots_checked": roots_checked,
        "failures": failures,
        "largest_Kx": largest_Kx,
        "smallest_Ky": smallest_Ky,
    }


def allocation_stress(rng):
    cases = failures = 0
    largest_excess = -math.inf
    for n in range(2, 7):
        for k in range(1, n+1):
            for tau in [.2, .7, .99, 1, 1.01, 1.2, 2, 5]:
                for budget in [.03, .3, 2, 15]:
                    active = max(
                        pb_tail([gammainc(tau, budget/q)]*q, k)
                        for q in range(k, n+1)
                    )
                    allocations = rng.dirichlet(np.ones(n), size=2000)*budget
                    values = [
                        pb_tail(gammainc(tau, allocation), k)
                        for allocation in allocations
                    ]
                    excess = max(values)-active
                    cases += 1
                    largest_excess = max(largest_excess, excess)
                    if excess > 5e-11:
                        failures += 1
    return {
        "parameter_cases": cases,
        "allocations_each": 2000,
        "failures": failures,
        "largest_excess_over_claimed_max": largest_excess,
    }


def boundary_stress():
    below_cases = below_failures = 0
    minimum_gain = math.inf
    for tau in [.05, .2, .5, .9, .99]:
        for n in range(3, 8):
            for k in range(1, n):
                for q in range(k, n):
                    budget = 3.0
                    base = np.zeros(n)
                    base[:q] = budget/q
                    base_value = pb_tail(gammainc(tau, base), k)
                    for epsilon in [1e-8, 1e-6, 1e-4]:
                        modified = base.copy()
                        modified[0] -= epsilon
                        modified[q] += epsilon
                        gain = pb_tail(gammainc(tau, modified), k)-base_value
                        below_cases += 1
                        minimum_gain = min(minimum_gain, gain)
                        if gain <= -1e-13:
                            below_failures += 1

    tau1_cases = tau1_failures = 0
    minimum_derivative = math.inf
    for n in range(2, 10):
        for k in range(2, n+1):
            for q in range(k, n):
                p = 1-np.exp(-4.0/q)
                new_derivative = (
                    math.comb(q, k-1)*p**(k-1)*(1-p)**(q-k+1)
                )
                donor_derivative = (
                    (1-p)*math.comb(q-1, k-1)
                    *p**(k-1)*(1-p)**(q-k)
                )
                difference = new_derivative-donor_derivative
                tau1_cases += 1
                minimum_derivative = min(minimum_derivative, difference)
                if difference <= 0:
                    tau1_failures += 1
    return {
        "tau_below_one_cases": below_cases,
        "failures_below_one": below_failures,
        "minimum_finite_gain": minimum_gain,
        "tau_equal_one_directional_cases": tau1_cases,
        "failures_tau_one": tau1_failures,
        "minimum_positive_directional_derivative": minimum_derivative,
    }


def main():
    rng = np.random.default_rng(SEED)
    py_rng = random.Random(SEED)
    result = {
        "scope": (
            "Independent finite diagnostics for Paper I-A; "
            "not proof of continuum statements."
        ),
        "commit": COMMIT,
        "symbolic_checks": symbolic_checks(),
        "mixed_tail_ratio_stress": mixed_tail_stress(py_rng),
        "marginal_peak_stress": marginal_peak_stress(),
        "shadow_log_concavity_stress": shadow_stress(rng),
        "one_small_stationary_stress": one_small_stress(),
        "allocation_random_stress": allocation_stress(rng),
        "shape_boundary_stress": boundary_stress(),
    }
    result["symbolic_all_passed"] = all(result["symbolic_checks"].values())
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(sanitize(result), indent=2, sort_keys=True)+"\n")
    print(json.dumps(sanitize(result), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
