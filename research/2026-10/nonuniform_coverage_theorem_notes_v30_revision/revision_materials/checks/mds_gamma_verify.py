#!/usr/bin/env python3
"""Reproducibility checks for the MDS active-uniform/Gamma audit.

The analytical proofs are primary.  Finite exact and numerical checks in this
script do not prove an inequality on a continuum or a global optimization
claim.  --full enlarges the original integer coefficient-sign grid from
40 x 80 to 200 x 400.  Random tests are deterministic via an explicit seed.
Dependencies: Python 3, sympy, mpmath, numpy, scipy.
"""
from __future__ import annotations
import argparse
import json
import math
import sys
from fractions import Fraction

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.special import gammainc
from scipy.stats import binom


def symbolic_checks():
    z, m, eta, zeta, w, delta = sp.symbols('z m eta zeta w delta', positive=True)
    h = z-m+1
    de = eta**2+h*eta-m
    dv = -zeta**2+h*zeta+m
    checks = {
        'product_riccati': sp.expand(zeta*de+eta*dv - (2*h*eta*zeta-(eta*zeta+m)*(zeta-eta))),
        'difference_riccati': sp.expand(dv-de - (-(zeta-eta)**2-2*eta*zeta+h*(zeta-eta)+2*m)),
        'L2_log_derivative': sp.factor(de/eta-dv/zeta+eta+zeta-(eta+zeta)*(2-m/(eta*zeta))),
    }
    dw = 2*h*w-(w+m)*delta
    dd = -delta**2-2*w+h*delta+2*m
    d2w_critical = (2*z*w-(w+m)*dd).subs(delta,2*h*w/(w+m))
    claimed = 2*w*(z-(m*m/w-w)-(m-w)/(m+w)*h*h)
    checks['critical_second_derivative'] = sp.factor(d2w_critical-claimed)
    checks['three_fifths_square_completion'] = sp.expand(z-sp.Rational(16,15)*m-h*h/4 + (z-m-1)**2/4+m/15)
    return {'identities':len(checks), 'all_exact_zero':all(v==0 for v in checks.values()),
            'residuals':{k:str(v) for k,v in checks.items()}}


def coefficient_checks(full):
    max_m,max_n = (200,400) if full else (40,80)
    failures=[];zeros=0
    for m in range(1,max_m+1):
        for n in range(1,max_n+1):
            N=m+n
            value=sum((2*(n-j)*(m-j)-m)*math.comb(N,j)
                      for j in range(min(m,n-1)+1))
            if value==0: zeros+=1
            good=(value==0) if n==m+1 else (value>0)
            if not good: failures.append({'m':m,'n':n,'numerator':str(value)})
    return {'m_max':max_m,'n_max':max_n,'cases':max_m*max_n,
            'zeros':zeros,'expected_zero_locus':'n=m+1','failures':failures}


def gamma_values(m,z):
    m,z=mp.mpf(m),mp.mpf(z)
    density=mp.exp(-z)*z**m/mp.gamma(m+1)
    cdf=mp.gammainc(m+1,0,z)/mp.gamma(m+1)
    survival=mp.gammainc(m+1,z,mp.inf)/mp.gamma(m+1)
    eta=m-z+z*density/survival
    zeta=z-m+z*density/cdf
    return eta,zeta


def gamma_grid_checks():
    mp.mp.dps=70
    ms=['0.001','0.1','0.5','1','2.3','10','30']
    zs=['0.01','0.1','0.5','1','3','10','30','100']
    failures=[];largest=mp.mpf(0);minimum=mp.inf;maximum=mp.mpf(0);cases=0
    for m_string in ms:
        m=mp.mpf(m_string)
        for z_string in zs:
            z=mp.mpf(z_string);eta,zeta=gamma_values(m,z)
            ratio=eta*zeta/m
            minimum=min(minimum,ratio);maximum=max(maximum,ratio);cases+=1
            de=mp.diff(lambda x:gamma_values(m,x)[0],z)
            dv=mp.diff(lambda x:gamma_values(m,x)[1],z)
            h=z-m+1
            residual=max(abs(z*de-(eta**2+h*eta-m)),abs(z*dv-(-zeta**2+h*zeta+m)))
            scaled=residual/(1+abs(eta)+abs(zeta))
            largest=max(largest,scaled)
            if not (mp.mpf('0.6')<ratio<1 and de<0 and dv>0 and scaled<mp.mpf('1e-55')):
                failures.append({'m':m_string,'z':z_string,'ratio':mp.nstr(ratio,18),
                                 'identity_relative_residual':mp.nstr(scaled,8)})
    return {'precision_decimal_digits':mp.mp.dps,'cases':cases,
            'm_grid':ms,'z_grid':zs,'minimum_product_over_m':mp.nstr(minimum,18),
            'maximum_product_over_m':mp.nstr(maximum,18),
            'largest_identity_relative_residual':mp.nstr(largest,8),'failures':failures}


def poisson_binomial_tail(probabilities,k):
    masses=np.array([1.0])
    for p in probabilities:
        masses=np.convolve(masses,np.array([1.0-p,p]))
    return float(masses[k:].sum())


def allocation_checks():
    rng=np.random.default_rng(20261011)
    shapes=[0.2,0.5,0.8,1.0,1.2,1.5,2.3,4.7]
    n=5;ks=[1,2,4,5];budgets=[0.25,2.0,12.0]
    failures=[];cases=0;tested_allocations=0;largest_excess=-math.inf
    for shape in shapes:
      for k in ks:
       for budget in budgets:
        candidates=[float(binom.sf(k-1,q,gammainc(shape,budget/q))) for q in range(k,n+1)]
        benchmark=max(candidates)
        if shape<1 or (shape==1 and k>=2):
            full=float(binom.sf(k-1,n,gammainc(shape,budget/n)))
            if abs(benchmark-full)>1e-12:
                failures.append({'kind':'full_uniform_support','shape':shape,'k':k,'M':budget})
        allocations=[]
        for concentration in [0.15,1.0,5.0]:
            allocations.extend(budget*rng.dirichlet(np.full(n,concentration),size=30))
        # Include nonuniform points on all proper active supports.
        for q in range(1,n):
            allocations.extend(np.r_[budget*p,np.zeros(n-q)]
                               for p in rng.dirichlet(np.ones(q),size=5))
        for alloc in allocations:
            value=poisson_binomial_tail(gammainc(shape,alloc),k)
            excess=value-benchmark;largest_excess=max(largest_excess,excess);tested_allocations+=1
            if excess>2e-12:
                failures.append({'kind':'sample_exceeds_active_uniform','shape':shape,'k':k,
                                 'M':budget,'excess':excess,'allocation':alloc.tolist()})
        cases+=1
    return {'cases':cases,'sampled_allocations':tested_allocations,
            'seed':20261011,'shapes':shapes,'n':n,'k_grid':ks,'M_grid':budgets,
            'largest_sample_excess_over_candidate_maximum':largest_excess,
            'tolerance':2e-12,'failures':failures,
            'scope':'Finite sampled comparisons only; not global numerical optimization.'}


def frozen_pair_counterexample():
    mp.mp.dps=70
    alpha=mp.mpf(9999)/10000
    shadow_theta=mp.mpf(10000)/10001
    F=lambda x: 1-mp.exp(-x)*(1+x)
    J=lambda x: F(x)+F(13-x)-alpha*F(x)*F(13-x)
    asymmetric=J(mp.mpf(3))
    center=J(mp.mpf('6.5'))
    endpoint=J(mp.mpf(0))
    # Alternating Taylor sums rigorously enclose E=exp(-1/2).
    # Every polynomial is bounded termwise using E_low for positive
    # coefficients and E_high for negative coefficients.
    E_low=sum((Fraction((-1)**j,2**j*math.factorial(j)) for j in range(62)),Fraction(0))
    E_high=sum((Fraction((-1)**j,2**j*math.factorial(j)) for j in range(61)),Fraction(0))
    alpha_exact=Fraction(9999,10000)
    midpoint_poly={6:Fraction(-4,10000),20:Fraction(-11,10000),
                   13:Fraction(15,10000),26:alpha_exact*Fraction(49,4)}
    endpoint_poly={0:Fraction(1,10000),6:Fraction(-4,10000),
                   20:Fraction(-11,10000),26:14-44*alpha_exact}
    def polynomial_lower_bound(coefficients):
        return sum((coefficient*(E_low if coefficient>0 else E_high)**power
                    for power,coefficient in coefficients.items()),Fraction(0))
    midpoint_lower=polynomial_lower_bound(midpoint_poly)
    endpoint_lower=polynomial_lower_bound(endpoint_poly)
    exact_certificate=(0<E_low<E_high<1
                       and midpoint_lower>Fraction(9,1000000)
                       and endpoint_lower>Fraction(12,1000000))
    return {'threshold':2,'pair_sum':13,'alpha':'9999/10000',
            'feasible_shadow_theta':'10000/10001',
            'shadow_identity_residual':mp.nstr(alpha-(1-(1-shadow_theta)/shadow_theta),8),
            'J_3_minus_J_center':mp.nstr(asymmetric-center,30),
            'J_3_minus_J_endpoint':mp.nstr(asymmetric-endpoint,30),
            'expected_counterexample_verified':asymmetric>center and asymmetric>endpoint,
            'exact_rational_certificate':{
                'verified':exact_certificate,
                'E_enclosure':'sum(j=0..61,(-1/2)^j/j!) < exp(-1/2) < sum(j=0..60,(-1/2)^j/j!)',
                'J_3_minus_J_center_strict_lower_bound':'9/1000000',
                'J_3_minus_J_endpoint_strict_lower_bound':'12/1000000',
                'arithmetic':'fractions.Fraction; termwise polynomial interval bounds'},
            'scope':'Disproves frozen-pair endpoint/midpoint collapse, not the active-uniform theorem.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true',help='Use 200 x 400 exact coefficient grid.')
    args=parser.parse_args()
    result={'scope':'Consistency checks; analytical proofs are primary.',
            'symbolic':symbolic_checks(),
            'original_integer_coefficients':coefficient_checks(args.full),
            'real_gamma_grid':gamma_grid_checks(),
            'allocation_samples':allocation_checks(),
            'frozen_pair_counterexample':frozen_pair_counterexample()}
    result['all_checks_passed']=(result['symbolic']['all_exact_zero']
        and not result['original_integer_coefficients']['failures']
        and not result['real_gamma_grid']['failures']
        and not result['allocation_samples']['failures']
        and result['frozen_pair_counterexample']['expected_counterexample_verified']
        and result['frozen_pair_counterexample']['exact_rational_certificate']['verified'])
    print(json.dumps(result,indent=2,sort_keys=True))
    return 0 if result['all_checks_passed'] else 1

if __name__=='__main__':
    sys.exit(main())
