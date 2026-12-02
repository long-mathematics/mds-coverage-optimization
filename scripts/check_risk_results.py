#!/usr/bin/env python3
"""Symbolic identities and high-precision examples for the risk phase proof.

The continuous optimizer theorem is proved in notes/mds_open_question_resolutions.tex. Finite
numerical comparisons below are supplementary diagnostics only.
"""
import json
import mpmath as mp
import sympy as sp

s, d, c = sp.symbols('s d c', positive=True)
x = s-d
y = s+d
Q = lambda u: (1+u)*sp.exp(-u)
C = sp.exp(s)*(s*sp.sinh(d)/d-sp.cosh(d))
T = d*d*sp.sinh(d)/(d*sp.cosh(d)-sp.sinh(d))
B = (sp.exp(2*s)+1+2*s-(1+s-d)*sp.exp(s+d)
     -(1+s+d)*sp.exp(s-d))/(s*s-d*d)
R = (1+c*Q(x))*(1+c*Q(y))
Rb = (1+c)*(1+c*Q(2*s))
den = (sp.exp(x)+c*(1+x))*(sp.exp(y)+c*(1+y))
assert sp.simplify((-sp.diff(R,d)/R-2*c*d*(c-C)/den).rewrite(sp.exp)) == 0
assert sp.simplify((sp.diff(C,d)-sp.exp(s)
                   *(d*sp.cosh(d)-sp.sinh(d))/d**2*(s-T)).rewrite(sp.exp)) == 0
assert sp.simplify(R-Rb-c*sp.exp(-2*s)*(s*s-d*d)*(c-B)) == 0
K=sp.exp(s)+(1+2*s)*sp.exp(-s)-s**3+s**2-2*s-2
assert all(sp.diff(K,s,j).subs(s,0)==0 for j in range(4))
assert sp.simplify(sp.diff(K,s,4)-sp.exp(-s)*(sp.exp(2*s)+2*s-7))==0
P=d*d+d*sp.sinh(d)*sp.cosh(d)-2*sp.sinh(d)**2
assert sp.simplify(sp.diff(P,d,2)-4*sp.sinh(d)*(d*sp.cosh(d)-sp.sinh(d)))==0
for j in range(3,12):
    assert sp.expand(sp.series(P,d,0,24).removeO()).coeff(d,2*j) == sp.Rational(2**(2*j-1)*(j-2),sp.factorial(2*j))

mp.mp.dps=60
s0=mp.findroot(lambda u:mp.exp(u)-1-2*u,(1,2))
sstar=mp.findroot(lambda u:mp.exp(u)+(1+2*u)*mp.exp(-u)-u**3+u**2-2*u-2,(4,5))
ss=mp.mpf('6.5')
tm=lambda v:v*v*mp.sinh(v)/(v*mp.cosh(v)-mp.sinh(v))
cm=lambda v:mp.exp(ss)*(ss*mp.sinh(v)/v-mp.cosh(v)) if v else mp.exp(ss)*(ss-1)
bm=lambda v:(mp.exp(2*ss)+1+2*ss-(1+ss-v)*mp.exp(ss+v)
             -(1+ss+v)*mp.exp(ss-v))/(ss*ss-v*v)
ds=mp.findroot(lambda v:tm(v)-ss,(4,6))
db=mp.findroot(lambda v:cm(v)-bm(v),(1,ds))
cb=cm(db)
dd=mp.findroot(lambda v:cm(v)-9999,(1,ds))
qm=lambda u:(1+u)*mp.exp(-u)
rm=lambda v:(1+9999*qm(ss-v))*(1+9999*qm(ss+v))
assert 0<dd<db<ds<ss
assert cm(0)<9999<cb<cm(ds)
assert rm(dd)<rm(0) and rm(dd)<rm(ss)
print(json.dumps({
    'status':'exact symbolic identities passed',
    'diagnostic_scope':'Decimals illustrate exact analytic characterizations; grids are not used as proofs.',
    'M0':mp.nstr(2*s0,40),
    'Mstar':mp.nstr(2*sstar,40),
    'M13':{
        'c_equal_to_unequal':mp.nstr(cm(0),40),
        'c_unequal_to_boundary':mp.nstr(cb,40),
        'theta_equal_to_unequal':mp.nstr(mp.log1p(cm(0)),40),
        'theta_unequal_to_boundary':mp.nstr(mp.log1p(cb),40),
        'rates_at_theta_log10000':[mp.nstr(ss-dd,40),mp.nstr(ss+dd,40)],
        'risk_optimum':mp.nstr(rm(dd),40),
        'risk_equal':mp.nstr(rm(0),40),
        'risk_boundary':mp.nstr(rm(ss),40),
    },
},indent=2))
