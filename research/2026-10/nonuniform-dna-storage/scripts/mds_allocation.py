"""Exact floating-point DP for Poissonized MDS recovery; exploratory only."""
from __future__ import annotations
import argparse
import math

def phi(t: int, x: float) -> float:
    if t < 1 or x < 0: raise ValueError("t>=1, x>=0 required")
    return -math.expm1(-x) if t == 1 else max(0.0, 1.0-math.exp(-x)*sum(x**j/math.factorial(j) for j in range(t)))

def poissonized_success(lambdas: list[float], k: int, t: int) -> float:
    if not 0 <= k <= len(lambdas): raise ValueError("invalid k")
    coeff=[1.0]
    for x in lambdas:
        p=phi(t,x)
        nxt=[0.0]*(len(coeff)+1)
        for j,v in enumerate(coeff):
            nxt[j]+=(1-p)*v
            nxt[j+1]+=p*v
        coeff=nxt
    return sum(coeff[k:])

def active_uniform_candidates(n:int,k:int,t:int,budget:float):
    if not 1<=k<=n or t<1 or budget<0: raise ValueError("invalid parameters")
    return [(q,poissonized_success([budget/q]*q+[0.0]*(n-q),k,t)) for q in range(k,n+1)]

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for name,typ in [('n',int),('k',int),('t',int),('budget',float)]: parser.add_argument('--'+name,type=typ,required=True)
    a=parser.parse_args()
    for q,val in active_uniform_candidates(a.n,a.k,a.t,a.budget):
        print(f"q={q}: success={val:.15g}")
