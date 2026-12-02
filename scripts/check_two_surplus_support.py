#!/usr/bin/env python3
"""Exact certificate for the t=2, m=2k+2 support supplement."""
from fractions import Fraction as F
from math import comb
import sympy as s

k,q,v=s.symbols('k q v', positive=True)
A=4*k/s.Integer(3)+k/(k+1)
B=4*k*k/s.Integer(9)+k/s.Integer(18)+k*k/(k+1)
H=1-A/q+B/q**2
S=A*q*q-4*B*q+A*B
assert s.factor(A*A-4*B+k*(14*k*k+7*k+2)/(9*(k+1)**2))==0
curvature=q*s.diff(q*s.diff(s.log(H),q),q)
assert s.simplify(curvature+q*S/(q*q-A*q+B)**2)==0
assert s.factor(s.diff(S,q).subs(q,k+1)-4*k*(2*k*k+3*k+10)/(9*(k+1)))==0
assert s.factor(S.subs(q,k+1)-k*(8*k**4-10*k**3+31*k*k+109*k+114)/(54*(k+1)**2))==0
assert s.factor(s.diff(S,q).subs(q,k)-2*k*(4*k*k-6*k-1)/(9*(k+1)))==0
assert s.factor(S.subs(q,k)-k*k*(8*k**3-58*k*k-17*k-5)/(54*(k+1)**2))==0
assert s.expand((8*k**3-58*k*k-17*k-5).subs(k,v+8))==8*v**3+134*v*v+591*v+243

# The positive shape factor comes from the first beta moment minus the
# k-times-(k+1)-recovery inclusion-exclusion term, at this exact budget.
beta_second=1-4*k/(3*q)+(4*k*k/s.Integer(9)+k/s.Integer(18))/q**2
correction=k*(q-k)/(k+1)/q**2
assert s.simplify(beta_second-correction-H)==0

def scaled_value(k_,q_):
    a=F(4*k_,3)+F(k_,k_+1)
    b=F(4*k_*k_,9)+F(k_,18)+F(k_*k_,k_+1)
    return F(comb(q_,k_),q_**(2*k_))*(1-a/q_+b/q_**2)

expected=[F(256,243),F(269001,229376),F(38273024,29296875),
          F(2880859375,1995383808),F(13948821209088,8816899947037),
          F(242125637007093,140737488355328)]
for ki,ratio in zip(range(2,8),expected):
    actual=scaled_value(ki,ki+1)/scaled_value(ki,ki)
    assert actual==ratio and actual>1

V=5*(q-1)*(9*q*q-30*q+29)/q**5
D=q*s.diff(s.log(V),q)
assert V.subs(q,2)==s.Rational(25,32)
assert V.subs(q,3)==s.Rational(200,243)
assert s.simplify(D.subs(q,2))==-s.Rational(3,5)
assert s.simplify((q*s.diff(D,q)).subs(q,2))==s.Rational(226,25)
print('PASS: all exact symbolic identities, shifted positivity polynomial,')
print('      six initial support ratios, and the nonconcavity counterexample.')
print('Scope: exact algebra accompanying the analytic proof; no formalization.')
