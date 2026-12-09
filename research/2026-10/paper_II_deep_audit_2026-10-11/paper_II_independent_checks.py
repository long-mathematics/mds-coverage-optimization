#!/usr/bin/env python3
import json, math, random
from math import factorial
import numpy as np
from scipy.special import gammainc
from scipy.optimize import brentq
import sympy as sp

SEED=20261011
rng=random.Random(SEED)
failures=[]
summary={}

def check(cond,label,**details):
    if not cond:
        failures.append({'check':label,**details})

def Phi(t,x):
    return float(gammainc(t,x))

def Psi(t,x):
    return math.exp(-x)*sum(x**j/math.factorial(j) for j in range(t))

def density(t,x):
    return math.exp(-x)*x**(t-1)/math.factorial(t-1)

def elast(t,x):
    return x*density(t,x)/Phi(t,x)

def eff(t,x):
    return Phi(t,x)/x

# symbolic identities
x,S=sp.symbols('x S', positive=True)
sym=0
for t in range(2,9):
    p=sp.exp(-x)*sum(x**j/sp.factorial(j) for j in range(t))
    check(sp.simplify(sp.diff(p,x)+sp.exp(-x)*x**(t-1)/sp.factorial(t-1))==0,'psi_derivative',t=t)
    check(sp.simplify(sp.diff(p,x,2)-sp.exp(-x)*x**(t-2)*(x-(t-1))/sp.factorial(t-1))==0,'psi_second',t=t)
    sym+=2
a,tt=sp.symbols('a t', positive=True)
G=(tt-1)*sp.log(a/(S-a))+S-2*a
check(sp.simplify(sp.diff(G,a)-(tt-1)*S/(a*(S-a))+2)==0,'G_first')
check(sp.simplify(sp.diff(G,a,2)+(tt-1)*S*(S-2*a)/(a**2*(S-a)**2))==0,'G_second')
sym+=2
summary['symbolic_identities']=sym

# two-point collapse grid
min_gap=float('inf'); collapse=0
for t in range(2,16):
    for Sval in [.01,.05,.2,.5,1,2,5,10,30,100]:
        best=min(Psi(t,0)+Psi(t,Sval),2*Psi(t,Sval/2))
        for j in range(1,1000):
            if j==500: continue
            av=Sval*j/1000
            gap=Psi(t,av)+Psi(t,Sval-av)-best
            min_gap=min(min_gap,gap)
            check(gap>=-5e-13,'two_point_grid',t=t,S=Sval,a=av,gap=gap)
            collapse+=1
summary['two_point_grid_cases']=collapse
summary['two_point_minimum_grid_gap']=min_gap

# staircase and localization
rho_selected={}; crossings=0; phase=0; loc=0
for t in range(2,21):
    hi=1.0
    while elast(t,hi)>1: hi*=2
    rho=brentq(lambda z:elast(t,z)-1,1e-8,hi,xtol=1e-13,rtol=1e-14)
    if t in (2,3,5,10,20): rho_selected[str(t)]=rho
    betas=[]
    for q in range(1,41):
        c=q/(q+1)
        xi=brentq(lambda z:math.log(eff(t,z))-math.log(eff(t,c*z)),rho*(1+1e-12),rho/c*(1-1e-12),xtol=1e-12,rtol=1e-13)
        beta=q*xi
        check(q*rho<beta<(q+1)*rho,'beta_interval',t=t,q=q,beta=beta,rho=rho)
        betas.append(beta);crossings+=1
    check(all(betas[i]<betas[i+1] for i in range(39)),'beta_order',t=t)
    for q in range(1,41):
        M=betas[0]/2 if q==1 else (betas[-1]*2 if q==40 else (betas[q-2]+betas[q-1])/2)
        vals=[r*Phi(t,M/r) for r in range(1,41)]
        win=max(range(1,41),key=lambda r:vals[r-1])
        check(win==q,'phase_winner',t=t,q=q,winner=win,M=M)
        y=M/rho
        candidates={min(40,max(1,math.floor(y))),min(40,max(1,math.ceil(y)))}
        check(win in candidates,'localization',t=t,q=q,candidates=sorted(candidates),ratio=y)
        phase+=1;loc+=1
    for q,beta in enumerate(betas[:10],1):
        vals=[r*Phi(t,beta/r) for r in range(1,41)]
        common=vals[q-1]
        check(abs(vals[q]-common)<1e-11,'boundary_tie',t=t,q=q,residual=vals[q]-common)
        check(all(v<common+1e-12 for j,v in enumerate(vals,1) if j not in (q,q+1)),'only_adjacent_tie',t=t,q=q)
summary['staircase_crossings']=crossings
summary['phase_checks']=phase
summary['localization_checks']=loc
summary['rho_values_selected']=rho_selected

# paper examples
check(abs(rho_selected['2']-1.793282132900761)<1e-12,'rho2_example')
for M,expected in [(5,3),(10,6),(20,10)]:
    vals=[10-q+q*Psi(2,M/q) for q in range(1,11)]
    check(min(range(1,11),key=lambda q:vals[q-1])==expected,'example_winner',M=M)

# Poisson-binomial distribution and DP

def pb_pmf(ps):
    a=[1.0]
    for p in ps:
        b=[0.0]*(len(a)+1)
        for j,v in enumerate(a):
            b[j]+=v*(1-p);b[j+1]+=v*p
        a=b
    return a
for _ in range(1500):
    n=rng.randint(1,14); k=rng.randint(1,n); ps=[rng.random() for _ in range(n)]
    d=[1.0]+[0.0]*(k-1)
    for p in ps:
        d=[(1-p)*d[j]+(p*d[j-1] if j else 0.0) for j in range(k)]
    check(abs((1-sum(d))-sum(pb_pmf(ps)[k:]))<2e-14,'dynamic_program')
summary['dynamic_program_checks']=1500

# Bernstein exact checks
min_bern=float('inf')
for _ in range(6000):
    n=rng.randint(1,20);ps=[rng.random() for _ in range(n)];pmf=pb_pmf(ps)
    mu=sum(ps);v=sum(p*(1-p) for p in ps);s=rng.random()*max(.1,n)
    upper=sum(pmf[j] for j in range(n+1) if j>=mu+s)
    lower=sum(pmf[j] for j in range(n+1) if j<=mu-s)
    bound=math.exp(-s*s/(2*v+2*s/3))
    check(upper<=bound+2e-13,'bernstein_upper')
    check(lower<=bound+2e-13,'bernstein_lower')
    min_bern=min(min_bern,bound-upper,bound-lower)
summary['bernstein_tail_checks']=12000
summary['smallest_bernstein_slack']=min_bern

# exact finite multinomial de-Poissonization checks

def comps(total,n):
    if n==1:
        yield (total,); return
    for first in range(total+1):
        for rest in comps(total-first,n-1):yield (first,)+rest

def multi_prob(c,p):
    coeff=factorial(sum(c))
    for z in c: coeff//=factorial(z)
    out=float(coeff)
    for z,pi in zip(c,p):out*=pi**z
    return out

def fixed_prob(m,p,t,k):
    return sum(multi_prob(c,p) for c in comps(m,len(p)) if sum(z>=t for z in c)>=k)

def pois_prob(lam,p,t,k):
    return sum(pb_pmf([Phi(t,lam*pi) for pi in p])[k:])
min_dep=float('inf')
for _ in range(1000):
    n=rng.randint(1,4);raw=[rng.random()+.01 for _ in range(n)];sm=sum(raw);p=[z/sm for z in raw]
    m=rng.randint(0,10);t=rng.randint(1,4);k=rng.randint(1,n);e=rng.uniform(.05,.9)
    fixed=fixed_prob(m,p,t,k)
    low=pois_prob((1-e)*m,p,t,k)-math.exp(-m*(-math.log(1-e)-e))
    high=pois_prob((1+e)*m,p,t,k)+math.exp(-m*(e-math.log(1+e)))
    check(low<=fixed+2e-13,'depoissonization_lower')
    check(fixed<=high+2e-13,'depoissonization_upper')
    min_dep=min(min_dep,fixed-low,high-fixed)
summary['depoissonization_checks']=2000
summary['smallest_depoissonization_slack']=min_dep

# perturbative bias remainder
min_bias=float('inf')
for _ in range(6000):
    n=rng.randint(1,20);raw=[rng.expovariate(1) for _ in range(n)];sm=sum(raw);p=[z/sm for z in raw]
    M=10**rng.uniform(-4,1.3);alpha=M/n;eps=[n*pi-1 for pi in p]
    s2=sum(e*e for e in eps)/n;s3=sum(abs(e)**3 for e in eps)/n;di=max(abs(e) for e in eps)
    cloud=sum(math.exp(-M*pi) for pi in p)
    rem=cloud/(n*math.exp(-alpha))-1-alpha*alpha*s2/2
    bound=alpha**3*math.exp(alpha*di)*s3/6
    check(abs(rem)<=bound+5e-13,'bias_remainder')
    min_bias=min(min_bias,bound-abs(rem))
summary['bias_remainder_checks']=6000
summary['smallest_bias_slack']=min_bias

# calibration domination
for _ in range(5000):
    n=rng.randint(1,14);k=rng.randint(1,n);t=rng.randint(1,5)
    raw=[rng.random()+.001 for _ in range(n)];sm=sum(raw);p=[z/sm for z in raw]
    ell=[pi*rng.random() for pi in p];M=10**rng.uniform(-3,3)
    true=sum(pb_pmf([Phi(t,M*pi) for pi in p])[k:])
    low=sum(pb_pmf([Phi(t,M*li) for li in ell])[k:])
    check(low<=true+2e-13,'calibration_domination')
summary['calibration_domination_checks']=5000


# finite two-stage conditional-environment checks
stage_checks=0
for _ in range(5000):
    rcount=rng.randint(1,8)
    raw=[rng.random()+.01 for _ in range(rcount)]; sm=sum(raw); weights=[z/sm for z in raw]
    qvals=[rng.random() for _ in range(rcount)]
    delta=rng.uniform(.01,.99); eta=rng.uniform(.01,.99)
    good=sum(w for w,qv in zip(weights,qvals) if qv>=1-delta)
    mean=sum(w*qv for w,qv in zip(weights,qvals))
    if good>=1-eta-1e-15:
        check(mean+2e-15>=(1-delta)*(1-eta),'two_stage_environment')
        stage_checks+=1
summary['two_stage_environment_checks']=stage_checks

# finite annealed Jensen checks for random probability environments
annealed_checks=0
for _ in range(2000):
    n=rng.randint(1,10); atoms=rng.randint(1,8)
    # Start with arbitrary atom vectors, then average over all coordinate permutations,
    # which makes every coordinate mean exactly 1/n.
    atom_clouds=[]
    M=10**rng.uniform(-3,2)
    for _a in range(atoms):
        raw=[rng.random()+.001 for _ in range(n)]; sm=sum(raw); p=[z/sm for z in raw]
        atom_clouds.append(sum(math.exp(-M*pi) for pi in p))
    annealed=sum(atom_clouds)/atoms
    check(annealed+2e-13>=n*math.exp(-M/n),'annealed_jensen')
    annealed_checks+=1
summary['annealed_jensen_checks']=annealed_checks

summary['failures']=failures
summary['all_checks_passed']=not failures
print(json.dumps(summary,indent=2,sort_keys=True))
raise SystemExit(0 if not failures else 1)
