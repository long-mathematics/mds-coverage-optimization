#!/usr/bin/env python3
"""Independent finite diagnostics for Paper I-B.

These checks are supplementary numerical/symbolic evidence, not proofs.
They do not import the repository's verification code.
"""
import json
import numpy as np
import mpmath as mp
import sympy as sp
from scipy.special import betainc, betaincinv, gammainc, gammaincinv, gammaln, betaln

COMMIT = "471e88fbf383095f79b5884717b20c676a3fd18b"
RNG = np.random.default_rng(20261011)

def V_real(q, k, tau, M):
    p = gammainc(tau, M/q)
    return betainc(k, q-k+1, p)

def K_real(q, k, tau, u):
    p = betaincinv(k, q-k+1, u)
    return q*gammaincinv(tau, p)

def log_density_integer(q, k, tau, M):
    x = M/q
    p = gammainc(tau, x)
    if not (0 < p < 1):
        return -np.inf
    logg = (tau-1)*np.log(x)-x-gammaln(tau)
    return (-np.log(q)-betaln(k,q-k+1)+(k-1)*np.log(p)
            +(q-k)*np.log1p(-p)+logg)

def quantile_ratio_derivative(q, r, k, tau, u):
    Kq = K_real(q,k,tau,u)
    Kr = K_real(r,k,tau,u)
    dq = np.exp(log_density_integer(q,k,tau,Kq))
    dr = np.exp(log_density_integer(r,k,tau,Kr))
    return 1/(Kq*dq)-1/(Kr*dr), Kq/Kr

def mp_gamma_cdf(tau,x):
    return mp.gammainc(tau,0,x)/mp.gamma(tau)

def mp_V(q,k,tau,M):
    q,tau,M = mp.mpf(q),mp.mpf(tau),mp.mpf(M)
    p = mp_gamma_cdf(tau,M/q)
    return mp.betainc(k,q-k+1,0,p,regularized=True)

def mp_logit_integer(q,k,tau,M):
    p = mp.gammainc(tau,0,M/q)/mp.gamma(tau)
    u = mp.gammainc(tau,M/q,mp.inf)/mp.gamma(tau)
    succ = mp.fsum(mp.binomial(q,j)*p**j*u**(q-j) for j in range(k,q+1))
    fail = mp.fsum(mp.binomial(q,j)*p**j*u**(q-j) for j in range(k))
    return mp.log(succ)-mp.log(fail)

def main():
    report = {"commit": COMMIT, "scope": "finite independent diagnostics; not proof"}

    # Exact symbolic curvature identity.
    x,c,k,q,r = sp.symbols("x c k q r", positive=True)
    logf_q = (k-1)*sp.log(1-sp.exp(-x))-(q-k+1)*x
    logf_r_c = (k-1)*sp.log(1-sp.exp(-c*x))-(r-k+1)*c*x
    curvature = sp.simplify(sp.diff(logf_r_c-logf_q,x,2))
    target = (k-1)*(sp.exp(x)/(sp.exp(x)-1)**2
                    -c**2*sp.exp(c*x)/(sp.exp(c*x)-1)**2)
    symbolic_residual = sp.simplify(curvature-target)
    report["symbolic_density_ratio_curvature_residual"] = str(symbolic_residual)

    # Broad double-precision check of strict scaled-Gamma quantile-ratio derivative.
    derivative_failures = []
    minimum_derivative = None
    minimum_case = None
    for _ in range(5000):
        kk = int(RNG.integers(2,10))
        qq = int(RNG.integers(kk,20))
        rr = int(RNG.integers(qq+1,30))
        tau = 1+10**RNG.uniform(-3,1.5)
        u = float(1/(1+np.exp(-RNG.uniform(-12,12))))
        derivative, ratio = quantile_ratio_derivative(qq,rr,kk,tau,u)
        if not np.isfinite(derivative) or derivative <= 0:
            derivative_failures.append(
                {"k":kk,"q":qq,"r":rr,"tau":tau,"u":u,
                 "derivative":float(derivative),"ratio":float(ratio)})
        if minimum_derivative is None or derivative < minimum_derivative:
            minimum_derivative = float(derivative)
            minimum_case = {"k":kk,"q":qq,"r":rr,"tau":tau,"u":u,
                            "ratio":float(ratio)}
    report["quantile_ratio_checks"] = {
        "cases": 5000, "failures": derivative_failures,
        "minimum_positive_derivative": minimum_derivative,
        "minimum_case": minimum_case}

    # High-precision real-support strict log-concavity checks.
    mp.mp.dps = 80
    high_precision_checked = 0
    logconcavity_failures = []
    minimum_gap = None
    minimum_gap_case = None
    for _ in range(1000):
        kk = int(RNG.integers(2,8))
        q0 = mp.mpf(str(RNG.uniform(kk,15)))
        q2 = mp.mpf(str(RNG.uniform(float(q0)+1e-4,20)))
        theta = mp.mpf(str(RNG.uniform(.001,.999)))
        q1 = mp.e**((1-theta)*mp.log(q0)+theta*mp.log(q2))
        tau = mp.mpf(1)+mp.mpf(10)**mp.mpf(str(RNG.uniform(-4,1.3)))
        M = mp.mpf(10)**mp.mpf(str(RNG.uniform(-5,2)))
        v0,v1,v2 = (mp_V(z,kk,tau,M) for z in (q0,q1,q2))
        if min(v0,v1,v2) < mp.mpf("1e-70") or min(1-v0,1-v1,1-v2) < mp.mpf("1e-60"):
            continue
        high_precision_checked += 1
        gap = mp.log(v1)-((1-theta)*mp.log(v0)+theta*mp.log(v2))
        if gap <= 0:
            logconcavity_failures.append(
                {"k":kk,"q0":str(q0),"q1":str(q1),"q2":str(q2),
                 "tau":str(tau),"M":str(M),"theta":str(theta),"gap":str(gap)})
        if minimum_gap is None or gap < minimum_gap:
            minimum_gap = gap
            minimum_gap_case = {
                "k":kk,"q0":mp.nstr(q0,20),"q1":mp.nstr(q1,20),
                "q2":mp.nstr(q2,20),"tau":mp.nstr(tau,20),
                "M":mp.nstr(M,20),"theta":mp.nstr(theta,20)}
    report["real_support_log_concavity_checks"] = {
        "attempted":1000,"usable":high_precision_checked,
        "failures":logconcavity_failures,
        "minimum_positive_gap":mp.nstr(minimum_gap,30),
        "minimum_gap_case":minimum_gap_case}

    # Exact-leading-tie cases: larger support must dominate for all sampled budgets.
    tie_failures = []
    tie_cases = 0
    minimum_tie_advantage = None
    minimum_tie_case = None
    for kk in range(2,7):
        for qq in range(kk,10):
            for rr in range(qq+1,min(13,qq+4)):
                tau = mp.log(mp.binomial(rr,kk)/mp.binomial(qq,kk))/(kk*mp.log(mp.mpf(rr)/qq))
                if tau <= 1:
                    continue
                tie_cases += 1
                for exponent in (-8,-4,-2,0,1,2,3):
                    M = mp.mpf(10)**exponent
                    advantage = mp_logit_integer(rr,kk,tau,M)-mp_logit_integer(qq,kk,tau,M)
                    if advantage <= 0:
                        tie_failures.append(
                            {"k":kk,"q":qq,"r":rr,"tau":str(tau),
                             "M":str(M),"advantage":str(advantage)})
                    if minimum_tie_advantage is None or advantage < minimum_tie_advantage:
                        minimum_tie_advantage = advantage
                        minimum_tie_case = {
                            "k":kk,"q":qq,"r":rr,"tau":mp.nstr(tau,25),
                            "M":mp.nstr(M,10)}
    report["leading_coefficient_tie_checks"] = {
        "pairs":tie_cases,"budgets_per_pair":7,"failures":tie_failures,
        "minimum_positive_logit_advantage":mp.nstr(minimum_tie_advantage,30),
        "minimum_case":minimum_tie_case}

    passed = (symbolic_residual == 0 and not derivative_failures
              and not logconcavity_failures and not tie_failures)
    report["all_checks_passed"] = bool(passed)
    print(json.dumps(report,indent=2))
    return 0 if passed else 1

if __name__ == "__main__":
    raise SystemExit(main())
