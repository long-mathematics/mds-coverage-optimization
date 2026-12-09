#!/usr/bin/env python3
"""Fresh first-pass audit checks. Finite diagnostics are not continuum proofs."""
import itertools, json
from fractions import Fraction
from pathlib import Path
import mpmath as mp
import sympy as s

def mass(ps, j):
    if j < 0 or j > len(ps): return s.Integer(0)
    return s.Add(*(s.Mul(*(p if b else 1-p for p,b in zip(ps,bits)))
                   for bits in itertools.product((0,1),repeat=len(ps)) if sum(bits)==j))
def tail(ps,k): return sum((mass(ps,j) for j in range(max(k,0),len(ps)+1)),s.Integer(0))
def main():
    exact={}
    for n in range(1,6):
        ps=s.symbols(f'p0:{n}')
        for k in range(1,n+1):
            f=tail(ps,k)
            exact[f'pivotal_n{n}_k{k}']=s.expand(s.diff(f,ps[0])-mass(ps[1:],k-1))==0
            if n>=2:
                beta=mass(ps[2:],k-1);gamma=mass(ps[2:],k-2)
                pair=tail(ps[2:],k)+beta*(ps[0]+ps[1])+(gamma-beta)*ps[0]*ps[1]
                exact[f'pair_n{n}_k{k}']=s.expand(f-pair)==0
                exact[f'mixed_second_n{n}_k{k}']=s.expand(s.diff(f,ps[0],ps[1])-(gamma-beta))==0
    z,m,w,d=s.symbols('z m W D',positive=True);h=z-m+1
    fw=(2*h*w-(w+m)*d)/z
    fd=(-d*d-2*w+h*d+2*m)/z
    # Differentiate along the full two-dimensional vector field FIRST, then specialize.
    second=s.diff(fw,z)+s.diff(fw,w)*fw+s.diff(fw,d)*fd
    critical=second.subs(d,2*h*w/(w+m))*z*z/(2*w)
    target=z-(m*m/w-w)-(m-w)/(m+w)*h*h
    exact['riccati_critical_second_via_full_vector_field']=s.factor(critical-target)==0
    for q in range(2,9):
        for k in range(2,q+1):
            ratio=Fraction(s.binomial(q,k-1),s.binomial(q-1,k-1))
            exact[f'exp_activation_q{q}_k{k}']=(ratio==Fraction(q,q-k+1) and ratio>1)
    # The unrestricted error-parameter claim is false even in a one-type model.
    success=Fraction(1,2);delta=eta=Fraction(2)
    invalid_domain={'model':'n=k=t=1, deterministic P=(1), M=log(2); deterministic calibration lower bound (1)',
                    'success_probability':'1/2','delta':'2','eta':'2',
                    'environment_premise_holds':success>=1-delta and 1>=1-eta,
                    'calibration_premise_holds':success>=1-delta and 1>=1-eta,
                    'claimed_bound':'1','conclusion_is_false':success<(1-delta)*(1-eta)}
    mp.mp.dps=70
    tau=mp.log(3)/(2*mp.log(mp.mpf(3)/2));k=2
    c=mp.power(2,-2*tau)
    leading=c/mp.gamma(tau+1)**2*(2*tau/(tau+1))*(mp.mpf(1)/2-mp.mpf(1)/3)
    def v(q,M):
        p=mp.gammainc(tau,0,M/q)/mp.gamma(tau)
        return mp.fsum(mp.binomial(q,j)*p**j*(1-p)**(q-j) for j in range(2,q+1))
    tie=[]
    for M in map(mp.mpf,('0.01','0.0001','0.000001')):
        diff=v(3,M)-v(2,M);ratio=diff/(leading*M**(2*tau+1))
        tie.append({'M':str(M),'positive':bool(diff>0),'normalized_difference':mp.nstr(ratio,25)})
    result={'scope':'Fresh finite symbolic and high-precision checks; not a proof-assistant or a proof of all real parameters.',
            'exact_checks':len(exact),'exact_results':exact,'all_exact_checks_passed':all(exact.values()),
            'missing_domain_counterexample':invalid_domain,
            'tie_breaking_diagnostic':{'tau':mp.nstr(tau,30),'k':2,'supports':[2,3],'cases':tie},
            'versions':{'sympy':s.__version__,'mpmath':mp.__version__}}
    assert all(exact.values()) and invalid_domain['conclusion_is_false'] and all(x['positive'] for x in tie)
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
