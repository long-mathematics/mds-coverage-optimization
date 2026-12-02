#!/usr/bin/env python3
"""Exact identities and high-precision diagnostics; not a universal proof."""
from fractions import Fraction
from math import factorial
import json
import mpmath as mp
import sympy as sp

z=sp.symbols('z', positive=True)
W=(z-1+z*z/(sp.exp(z)-z-1))/(z+1)
H=2*sp.exp(z)+2*(z+1)*sp.exp(-z)-z**3-2*z-4
assert sp.simplify(sp.diff(W,z)*(z+1)**2*(sp.exp(z)-z-1)**2-sp.exp(z)*H)==0
assert sp.simplify(sp.diff(H,z,4)-2*sp.exp(-z)*(sp.exp(2*z)+z-3))==0
assert all(sp.diff(H,z,j).subs(z,0)==0 for j in range(4))

u=1-z*sp.exp(z)*sp.expint(1,z)
v=z/(1-sp.exp(-z))
L=2*z+2-v
d=u-1/L
assert sp.simplify(z*sp.diff(u,z)-(z+1)*u+1)==0
assert sp.simplify(sp.diff(u*v,z)-v*L*d/z)==0
N=2*(z*z+z+1-sp.exp(z))/(sp.exp(z)-1)
assert sp.simplify(sp.diff(sp.exp(-z)*d/z,z)-sp.exp(-z)*N/(z*z*L*L))==0

# A rigorous elementary counterexample to a possible 2/pi lower constant.
taylor_lower=sum((Fraction(5,2)**j/factorial(j) for j in range(8)),Fraction())
assert taylor_lower==Fraction(1565159,129024)
assert taylor_lower>Fraction(387,32)
assert Fraction(3,7)+Fraction(25,1)/(14*Fraction(387,32)-49)==Fraction(7,11)

mp.mp.dps=70
hf=lambda x: 2*mp.exp(x)+2*(x+1)*mp.exp(-x)-x**3-2*x-4
wf=lambda x: (x-1+x*x/(mp.exp(x)-x-1))/(x+1)
u0=lambda x: 1-x*mp.exp(x)*mp.e1(x)
v0=lambda x: x/(-mp.expm1(-x))
l0=lambda x: 2*x+2-v0(x)
z2=mp.findroot(hf,(mp.mpf('2.3'),mp.mpf('2.5')))
z0=mp.findroot(lambda x:u0(x)-1/l0(x),(mp.mpf('1.3'),mp.mpf('1.5')))
assert abs(hf(z2))<mp.mpf('1e-60')
assert abs(u0(z0)-1/l0(z0))<mp.mpf('1e-60')

def normalized_product(a,x):
    # Integral representation avoids catastrophic cancellation as a tends to zero.
    pa=mp.quad(lambda y:mp.exp(-y)*(1+y/x)**a,[0,1,mp.inf])
    eta_over_a=mp.quad(lambda y:mp.exp(-y)*(1+y/x)**a*y/(x+y),[0,1,mp.inf])/pa
    lower=mp.quad(lambda r:mp.exp(x*r)*(1-r)**a,[0,1])
    zeta=1+x*mp.quad(lambda r:r*mp.exp(x*r)*(1-r)**a,[0,1])/lower
    return eta_over_a*zeta

limits=[]
for power in (2,4,6):
    a=mp.mpf(10)**(-power)
    value=normalized_product(a,z0)
    limits.append({'a':str(a),'normalized_product':mp.nstr(value,40)})
assert abs(normalized_product(mp.mpf('1e-6'),z0)-u0(z0)*v0(z0))<mp.mpf('1e-8')
print(json.dumps({
 'status':'exact symbolic and rational checks passed',
 'scope':'The displayed decimal constants and small-shape convergence are high-precision diagnostics, not a proof of the universal conjecture.',
 'shape_two':{'minimizer':mp.nstr(z2,50),'constant':mp.nstr(wf(z2),50)},
 'shape_one_boundary':{'minimizer':mp.nstr(z0,50),'constant':mp.nstr(u0(z0)*v0(z0),50)},
 'small_shape_diagnostics':limits,
},indent=2))
