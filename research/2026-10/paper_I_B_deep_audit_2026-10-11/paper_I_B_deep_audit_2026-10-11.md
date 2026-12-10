# Deep audit of Paper I-B: the global Gamma/MDS support staircase

**Audit date:** October 11, 2026  
**Repository commit:** `471e88fbf383095f79b5884717b20c676a3fd18b`  
**Manuscript:** *Optimal Allocations for Gamma Completion and MDS Recovery*  
**Scope:** cumulative-hazard geometry; exponential density-ratio crossing; quantile transfer; endpoint inversion; strict Prékopa step; adjacent and global phase deductions; all equality and boundary cases.

## Executive verdict

The Paper I-B proof passes this deep audit. I found no fatal gap, no false theorem statement, and no missing case that requires weakening the complete pairwise-crossing theorem, strict logarithmic-support concavity, or the global support staircase.

The proof is logically modular:

1. the previously established strict decrease of the Gamma hazard elasticity gives strict geometric concavity of the cumulative hazard;
2. a scaled exponential order-statistic density ratio is strictly log-concave;
3. this yields strict increase of the exponential quantile ratio;
4. inverse cumulative-hazard geometry transfers the ratio order to scaled Gamma order statistics;
5. fixed-parameter endpoint inversions classify every pair of support curves;
6. an independent exponential-spacing/Prékopa argument proves strict log-concavity in logarithmic support;
7. adjacent ties are therefore global ties, transition budgets are strictly ordered, and the active-uniform theorem supplies all allocation equality cases.

### Severity summary

| Classification | Count | Finding |
|---|---:|---|
| Fatal or major mathematical defects | 0 | None found |
| Theorem statements requiring correction | 0 | None found |
| Equality cases requiring correction | 0 | None found |
| Minor expository/formalization improvements | 3 | Make endpoint inversion explicit; state convex/Borel applicability before invoking Prékopa; slightly expand the density-ratio lemma's nonemptiness/sign argument |
| Optional notation improvement | 1 | In the beta-form remark, avoid reusing `t` as a Laplace parameter |

The three recommended edits are proof-explicating repairs, not changes in mathematical content.

---

## 1. Objects and claims audited

For a common unit-rate Gamma shape $`\tau>1`$, decoding threshold $`k\ge2`$, and integer support $`q\ge k`$, Paper I defines
```math
V_q(M)=\Pr\!\left(\mathop{\mathrm{Bin}}\nolimits(q,F_\tau(M/q))\ge k\right).
```
Equivalently, if $`Y_{(k:q)}`$ is the $`k`$-th order statistic of $`q`$ iid $`\Gamma(\tau,1)`$ variables, then $`V_q`$ is the distribution function of $`qY_{(k:q)}`$.

The leading small-budget coefficient is
```math
c_{k,\tau}(q)=\frac{\binom qk}{q^{\tau k}},
```
and $`q_0`$ is the largest integer maximizing it over the feasible support range.

The new principal conclusions are:

- if $`q\lt r`$ and $`c(r)\ge c(q)`$, then $`V_r>V_q`$ for every positive budget;
- if $`c(r)\lt c(q)`$, the two curves cross once and transversely, from $`q`$ to $`r`$;
- there is a positive real-support interpolation strictly log-concave in $`\log q`$;
- supports below $`q_0`$ never optimize;
- the optimal support visits $`q_0,q_0+1,\ldots,n`$ in order;
- exactly two adjacent supports tie at each phase boundary;
- the active-uniform allocation theorem converts these support statements into a complete allocation equality classification.

All of these conclusions are supported by the audited proof.

---

## 2. Dependency and circularity audit

The new proof uses the following earlier Paper I inputs:

- the Gamma tail-to-density ratio $`P=(1-F_\tau)/g_\tau`$;
- the identity

  ```math
  \eta_\tau(x)=-\frac{xP'(x)}{P(x)}
              =\frac{x h'(x)}{h(x)},
  \qquad h=\frac{g_\tau}{1-F_\tau};
  ```

- strict decrease of $`\eta_\tau`$ for $`\tau>1`$;
- fixed-parameter small- and large-budget asymptotics;
- the active-uniform allocation theorem, but only at the final conversion from support sizes to all maximizing allocations.

It does **not** use:

- Paper II's expected-cloud staircase;
- the local Hessian criterion;
- a claimed unimodality of a ratio of Gamma completion densities;
- the common-response optimizer criterion;
- the numerical support-phase script.

There is no circularity. Pairwise support comparison and support log-concavity are proved before the allocation staircase; the allocation theorem was already established independently.

---

## 3. Cumulative-hazard geometry

Let
```math
S(x)=1-F_\tau(x),\qquad
h(x)=\frac{g_\tau(x)}{S(x)},\qquad
A(x)=-\log S(x)=\int_0^x h(t)\,dt.
```
For $`\tau>1`$, the earlier argument gives
```math
\eta_\tau(x)=\frac{x h'(x)}{h(x)}>0
```
and $`\eta_\tau`$ strictly decreasing.

The manuscript uses
```math
\frac{A(x)}{xh(x)}
=\int_0^1\frac{h(xv)}{h(x)}\,dv.
```
This is exact by $`t=xv`$. For every $`0\lt v<1`$,
```math
\frac{d}{d\log x}\log\frac{h(xv)}{h(x)}
=\eta_\tau(xv)-\eta_\tau(x)>0.
```
Thus the integrand is strictly increasing in $`x`$ for every $`v\in(0,1)`$, and the integral is strictly increasing. Therefore
```math
\alpha(x):=\frac{xh(x)}{A(x)}
=\frac{d}{d\log x}\log A(x)
```
is positive and strictly decreasing. Hence
```math
s\longmapsto \log A(e^s)
```
is strictly concave.

If $`T=A^{-1}`$, then
```math
e_T(y):=\frac{yT'(y)}{T(y)}
=\frac{A(T(y))}{T(y)h(T(y))}
=\frac1{\alpha(T(y))}.
```
Since $`T`$ increases and $`\alpha`$ strictly decreases, $`e_T`$ strictly increases. Equivalently,
```math
s\longmapsto\log T(e^s)
```
is strictly convex.

### Assessment

This module is correct. It requires no endpoint differentiation and no hidden integrability assumption: strict increase of the integrand is pointwise, and the integral identity is finite for each $`x>0`$. The value $`v=0`$ is immaterial.

---

## 4. Density-ratio crossing lemma

The lemma assumes positive continuous probability densities $`f,g`$ on $`(0,\infty)`$ and strict concavity of
```math
H(x)=\log\frac{g(x)}{f(x)}.
```
Then
```math
I=\{x:g(x)>f(x)\}=\{H>0\}
```
is an interval because a superlevel set of a concave function is convex.

Two small details are implicit but valid:

1. $`I`$ is nonempty. Otherwise $`g\le f`$ everywhere, and equality of total masses plus continuity forces $`g=f`$, contradicting strict concavity of $`H`$.
2. $`I`$ is not all of $`(0,\infty)`$, since otherwise $`\int g>\int f`$.

Strict concavity prevents $`H=0`$ on an interval. Therefore, to the left of $`I`$, the cumulative difference
```math
D(x)=\int_0^x(g-f)
```
is strictly negative whenever that side exists. To the right,
```math
D(x)=-\int_x^\infty(g-f)>0.
```
On $`I`$, $`D'=g-f>0`$. Hence there is at most one interior zero; if it exists, it lies in $`I`$, has positive derivative, and crosses from negative to positive.

### Assessment

The lemma is correct. For referee and formalization clarity, I recommend adding the two explicit sentences above about nonemptiness and strict signs on the complement.

---

## 5. Exponential quantile-ratio monotonicity

For the $`k`$-th order statistic from $`q`$ iid unit exponentials,
```math
f_q(x)
=k\binom qk(1-e^{-x})^{k-1}e^{-(q-k+1)x}.
```
For $`q\lt r`$, adding observations strictly raises the completion CDF at every $`x>0`$, so
```math
Q_q(u)>Q_r(u),\qquad 0\lt u<1.
```

Fix $`u`$, write
```math
a=Q_q(u),\qquad b=Q_r(u),\qquad c=b/a\in(0,1),
```
and compare $`f_q(x)`$ with the density $`c f_r(cx)`$. Their log ratio has second derivative
```math
\frac{d^2}{dx^2}\log\frac{c f_r(cx)}{f_q(x)}
=
\frac{k-1}{x^2}\bigl[\Phi(x)-\Phi(cx)\bigr],
\qquad
\Phi(x)=\left(\frac{x}{2\sinh(x/2)}\right)^2.
```
The identity was independently symbolically verified.

The function $`\Phi`$ is strictly decreasing: with $`z=x/2`$, the required sign is equivalent to
```math
\sinh z-z\cosh z<0,
```
whose derivative is $`-z\sinh z<0`$ and whose limit at zero is zero. Hence the scaled log density ratio is strictly concave.

The CDFs of $`f_q(x)`$ and $`c f_r(cx)`$ agree at $`x=a`$:
```math
F_q(a)=u=F_r(b)=F_r(ca).
```
The density-ratio crossing lemma therefore gives
```math
c f_r(b)>f_q(a),
```
or
```math
b f_r(b)>a f_q(a).
```
Using $`Q'(u)=1/f(Q(u))`$,
```math
\frac{d}{du}\log\frac{Q_q(u)}{Q_r(u)}
=
\frac1{a f_q(a)}-\frac1{b f_r(b)}>0.
```

### Assessment

This proof is complete and correctly oriented. The scaling density is normalized, the common-CDF point is exactly $`a`$, and the conclusion is strict for every $`u\in(0,1)`$.

---

## 6. Quantile transfer through the inverse cumulative hazard

The transfer lemma assumes $`a>b>0`$, $`a',b'>0`$, and
```math
(\log a-\log b)'>0.
```
For increasing differentiable $`T`$ with positive nondecreasing elasticity,
```math
A_1=(\log a)',\qquad B_1=(\log b)',
```
and
```math
\frac{d}{du}\log\frac{T(a)}{T(b)}
=e_T(a)A_1-e_T(b)B_1.
```
The decomposition
```math
e_T(a)(A_1-B_1)+(e_T(a)-e_T(b))B_1
```
is strictly positive. The first term is already strictly positive; no strict increase of $`e_T`$ is needed.

For Gamma $`Y`$, the cumulative-hazard transform satisfies
```math
A(Y)\sim\mathop{\mathrm{Exp}}\nolimits(1).
```
Because $`A`$ is increasing,
```math
Y_{(k:q)}\stackrel d=T(X_q),
```
where $`X_q`$ is the exponential $`k`$-th order statistic. Thus the quantile of $`qY_{(k:q)}`$ is
```math
K_q(u)=qT(Q_q(u)).
```
The constant factor $`q/r`$ disappears after logarithmic differentiation, and the preceding modules give
```math
\frac{d}{du}\log\frac{K_q(u)}{K_r(u)}>0.
```

### Assessment

Correct. All inverse functions are differentiable because the relevant densities and hazards are strictly positive on $`(0,\infty)`$.

---

## 7. Endpoint inversion

This is mathematically sound but is the one place where the manuscript compresses a standard inversion argument into “the asymptotic gives the quantile limit.”

### Small endpoint

For fixed $`q`$,
```math
V_q(M)\sim
\frac{c(q)}{\Gamma(\tau+1)^k}M^{\tau k}
\qquad(M\downarrow0).
```
For a continuous strictly increasing function $`F(x)\sim ax^p`$, its inverse obeys
```math
F^{-1}(u)\sim (u/a)^{1/p}.
```
Therefore
```math
\lim_{u\downarrow0}\frac{K_q(u)}{K_r(u)}
=
\left(\frac{c(r)}{c(q)}\right)^{1/(\tau k)}.
```

### Large endpoint

For fixed $`q`$,
```math
1-V_q(M)\sim C_qM^{d_q}e^{-a_qM},
\qquad
a_q=\frac{q-k+1}{q}.
```
Hence
```math
-\log(1-V_q(M))=a_qM+O(\log M).
```
If $`L=\log(1/(1-u))`$, monotone inversion gives
```math
K_q(u)\sim \frac{L}{a_q}
=\frac{q}{q-k+1}\log\frac1{1-u}.
```
Indeed, $`O(\log M)=o(M)`$, so for every $`\varepsilon>0`$,
```math
(a_q-\varepsilon)M\le -\log(1-V_q(M))
\le(a_q+\varepsilon)M
```
eventually, and inversion gives the limit.

Thus
```math
\lim_{u\uparrow1}\frac{K_q(u)}{K_r(u)}
=
\frac{q(r-k+1)}{r(q-k+1)}>1,
```
because the excess over one has numerator $`(r-q)(k-1)>0`$.

### Assessment and recommendation

No gap. I recommend adding a two-sentence monotone-inversion justification, or a reusable elementary inversion lemma, because this is proof-critical and will otherwise become an implicit formalization obligation.

The manuscript correctly says all parameters are fixed; no uniformity in growing $`q,r,k,\tau`$ is claimed.

---

## 8. Complete pairwise crossing classification

The ratio
```math
R(u)=\frac{K_q(u)}{K_r(u)}
```
is continuous and strictly increasing.

- If $`c(r)>c(q)`$, then $`R(0+)>1`$, hence $`R(u)>1`$ for all $`u>0`$.
- If $`c(r)=c(q)`$, then $`R(0+)=1`$, and strict increase still yields $`R(u)>1`$ for every $`u>0`$.
- If $`c(r)\lt c(q)`$, then $`R(0+)<1\lt R(1-)`$, so it equals one exactly once.

For strictly increasing continuous CDFs, $`K_q>K_r`$ is equivalent to $`V_q\lt V_r`$. In the crossing case, if
```math
\beta=K_q(u_*)=K_r(u_*),
```
then for $`M<\beta`$ one has $`V_q(M)>V_r(M)`$, while for $`M>\beta`$ the inequality reverses.

At the crossing,
```math
0<
\frac{d}{du}\log\frac{K_q}{K_r}
=
\frac1{\beta V_q'(\beta)}
-\frac1{\beta V_r'(\beta)}.
```
Since both densities are positive,
```math
V_r'(\beta)>V_q'(\beta)>0.
```

### Assessment

The classification, crossing direction, leading-coefficient equality case, and transversality are all correct.

---

## 9. Strict Prékopa step and logarithmic-support concavity

For integer $`q\ge k`$, the exponential $`k`$-th order statistic has the spacing representation
```math
X_q\stackrel d=\sum_{j=0}^{k-1}\frac{E_j}{q-j}.
```
After the cumulative-hazard transform,
```math
V_q(M)
=
\Pr\!\left(
\sum_{j=0}^{k-1}\frac{E_j}{1-j/q}
\le qA(M/q)
\right).
```
The same formula defines a real-support interpolation for every real $`q\ge k`$.

Put $`s=\log q`$ and $`U_j=\log E_j`$. Their joint density is
```math
\rho(u)=\exp\!\left(\sum_j(u_j-e^{u_j})\right),
```
which is positive and log-concave. Define
```math
L(u,s)
=
\log\sum_{j=0}^{k-1}
\exp\!\bigl(u_j-\log(1-je^{-s})\bigr),
```
and
```math
b_M(s)=s+\log A(Me^{-s}).
```
Then
```math
\widetilde V(e^s,M)=\mu(K_s),
\qquad
K_s=\{u:L(u,s)\le b_M(s)\}.
```

### Joint convexity and strict boundary concavity

Each function
```math
u_j-\log(1-je^{-s})
```
is jointly convex in its relevant variables, and log-sum-exp is convex and coordinatewise increasing. Hence $`L`$ is jointly convex. In particular, each $`K_s`$ is a closed convex Borel set.

If
```math
\varphi(t)=\log A(e^t),
```
then
```math
b_M(s)=s+\varphi(\log M-s).
```
Since $`\varphi`$ is strictly concave, $`b_M`$ is strictly concave.

For $`s_\theta=(1-\theta)s_0+\theta s_1`$, let
```math
\delta=b_M(s_\theta)-(1-\theta)b_M(s_0)-\theta b_M(s_1)>0.
```
Joint convexity yields
```math
(1-\theta)K_{s_0}+\theta K_{s_1}
\subseteq
K_\theta^-,
```
where
```math
K_\theta^-=
\{u:L(u,s_\theta)\le b_M(s_\theta)-\delta\}.
```

### Application of Prékopa

Prékopa's 1973 theorem states that the measure generated by a log-concave density is a log-concave measure. Since the $`K_s`$ are convex,
```math
\mu(K_\theta^-)
\ge
\mu(K_{s_0})^{1-\theta}\mu(K_{s_1})^\theta.
```

The manuscript then proves strictness without an equality theorem. The shell
```math
\{u:b_M(s_\theta)-\delta\lt L(u,s_\theta)\lt b_M(s_\theta)\}
```
is nonempty because
```math
L(u+t\mathbf1,s)=L(u,s)+t
```
lets one move any point to any desired finite level. It is open by continuity of $`L`$. Because $`\rho>0`$ everywhere, the shell has positive $`\mu`$-measure. Therefore
```math
\mu(K_{s_\theta})
>
\mu(K_\theta^-)
\ge
\mu(K_{s_0})^{1-\theta}\mu(K_{s_1})^\theta.
```

This proves strict concavity of
```math
s\mapsto\log\widetilde V(e^s,M).
```

### Assessment and recommendation

This is a valid strictness argument. It is stronger and cleaner than invoking an equality classification for Prékopa–Leindler.

For maximum citation and formalization precision, add one sentence before applying the theorem:

> Since $`L(\cdot,s)`$ is convex, $`K_{s_0}`$ and $`K_{s_1}`$ are closed convex Borel sets; Prékopa's theorem that a log-concave density generates a log-concave measure therefore gives ...

This makes explicit exactly why the original set-form theorem applies. The current text is still mathematically correct.

---

## 10. Adjacent ties and global transition order

Let
```math
f(s)=\log\widetilde V(e^s,M).
```
If $`V_q(M)=V_{q+1}(M)`$, the secant slope of $`f`$ between
$`\log q`$ and $`\log(q+1)`$ is zero. Strict concavity implies:

- every secant ending at $`\log q`$ from the left has positive slope;
- every secant beginning at $`\log(q+1)`$ to the right has negative slope.

Thus every other feasible support has strictly smaller value. An adjacent tie is a global tie, and there are exactly two maximizing supports there.

The continuous leading coefficient satisfies
```math
\frac{d^2}{ds^2}\log c(e^s)
=
-\sum_{j=1}^{k-1}\frac{je^s}{(e^s-j)^2}<0.
```
Its integer sequence is strictly unimodal, except for a possible tie at two adjacent integers. By taking $`q_0`$ to be the larger maximizer,
```math
c(q)>c(q+1)\qquad(q_0\le q\lt n).
```
Hence every adjacent pair from $`q_0`$ onward has one genuine crossing.

At $`M=\beta_q`$, the adjacent-tie lemma gives
```math
V_{q+1}(\beta_q)>V_{q+2}(\beta_q).
```
The pair $`q+1,q+2`$ crosses once, from the former to the latter, so
```math
\beta_q<\beta_{q+1}.
```

For $`r\lt q_0`$,
```math
c(q_0)\ge c(r),
```
and the pairwise theorem gives
```math
V_{q_0}(M)>V_r(M)
```
for every $`M>0`$. These supports are permanently dominated.

Between consecutive transition budgets, chaining the adjacent inequalities makes exactly one support optimal. At a transition, strict log-support concavity makes exactly the adjacent pair optimal.

### Assessment

The deduction is complete. There is no hidden assumption that $`q_0=k`$, and the proof correctly treats a leading-coefficient tie by discarding the smaller tied support from the phase list.

---

## 11. Nonadjacent crossings

For $`q_0\le q\lt r-1`$, strict decrease of the leading coefficients after $`q_0`$ ensures a unique crossing of $`q,r`$.

At $`\beta_q`$, support $`q`$ exceeds $`r`$; at $`\beta_{r-1}`$, support $`r`$ exceeds $`q`$. Hence
```math
\beta_q<\beta_{q,r}<\beta_{r-1}.
```
At the nonadjacent crossing, strict logarithmic-support concavity makes every intermediate support strictly larger than the common endpoint value. Thus it is not a global tie.

### Assessment

Correct, including both strict inequalities.

---

## 12. Equality and edge-case audit

| Case | Correct conclusion |
|---|---|
| $`c(r)>c(q)`$, $`q\lt r`$ | $`r`$ strictly dominates for every $`M>0`$ |
| $`c(r)=c(q)`$, $`q\lt r`$ | $`r`$ still strictly dominates for every $`M>0`$ |
| $`c(r)\lt c(q)`$ | exactly one transverse crossing, from $`q`$ to $`r`$ |
| leading maximum unique | $`q_0`$ is that support |
| leading maximum tied at adjacent supports | the larger tied support is $`q_0`$; the smaller is never optimal |
| $`q_0\lt n`$ | phases are $`q_0,q_0+1,\ldots,n`$, all on nonempty open intervals |
| $`q_0=n`$ | crossing list empty; full support uniquely optimal for all $`M>0`$ |
| phase boundary $`\beta_q`$ | exactly supports $`q,q+1`$ maximize |
| allocation equality at $`\beta_q`$ | exactly permutations of the two corresponding active-uniform vectors |
| nonadjacent pair crossing | never a global tie; all intermediate supports are better |
| $`k=n`$ | $`q_0=n`$; full uniformity is uniquely optimal |
| $`k=1`$ | outside I-B; original one-support/$`\tau=1`$ constant/full-support classifications remain |
| $`0<\tau\le1`$ | outside I-B; original classifications remain |
| $`M=0`$ | excluded from the staircase theorem; no positive-budget equality statement is improperly extended |

No equality case is missing or overstated.

---

## 13. Independent finite diagnostics

An independent script, not importing repository code, performed:

- an exact symbolic check of the scaled exponential density-ratio curvature identity;
- 5,000 random checks of positivity of the scaled-Gamma quantile-ratio derivative;
- 916 usable 80-digit real-support strict log-concavity tests;
- 90 exact leading-coefficient-tie constructions, at seven budgets each.

All checks passed. The smallest observed positive quantities were deliberately close to degenerate regimes ($`\tau\downarrow1`$, large support, or extreme budget), which is useful stress evidence but not proof.

See:

- `paper_I_B_independent_checks.py`
- `paper_I_B_independent_checks.json`

---

## 14. Recommended localized edits

These edits improve auditability without changing theorem content.

### Edit A: endpoint inversion

After each endpoint asymptotic, add an explicit monotone-inversion sentence. Suggested text:

> Since $`V_q`$ is continuous and strictly increasing, the standard inversion rule $`F(x)\sim ax^p\Rightarrow F^{-1}(u)\sim(u/a)^{1/p}`$ gives the zero-endpoint quantile limit. Likewise, $`-\log(1-V_q(M))=a_qM+o(M)`$ implies $`K_q(u)\sim a_q^{-1}\log(1/(1-u))`$.

### Edit B: Prékopa applicability

Suggested text:

> For fixed $`s`$, $`L(\cdot,s)`$ is convex, so $`K_s`$ and $`K_\theta^-`$ are closed convex Borel sets. Since $`\rho`$ is log-concave, Prékopa's theorem makes $`\mu`$ a log-concave measure; hence the Minkowski-set inequality applies to $`K_{s_0},K_{s_1}`$.

This also makes the citation wording exact: Theorem 2 establishes log-concavity of the generated measure.

### Edit C: density-ratio lemma

Add:

> The interval $`I=\{g>f\}`$ is nonempty: if $`g\le f`$ everywhere, equality of total masses and continuity would force $`g=f`$, contrary to strict concavity of $`\log(g/f)`$. The same strictness shows that the cumulative difference is strictly negative before $`I`$ and strictly positive after it.

### Optional edit D: beta remark notation

Rename the Laplace parameter $`t`$ to $`z`$ or $`a`$, avoiding collision with the integer Poisson threshold used elsewhere.

---

## 15. Formalization decomposition

A formal proof should be divided into the following modules:

1. **Gamma hazard geometry**
   - cumulative hazard and inverse;
   - hazard elasticity;
   - geometric concavity and inverse elasticity.

2. **Exponential order statistics**
   - exact density;
   - strict stochastic order under additional samples;
   - scaled density-ratio curvature;
   - one-crossing lemma;
   - quantile derivative formula.

3. **Quantile transfer**
   - inverse cumulative-hazard transform;
   - elasticity transfer;
   - scaled Gamma quantile order.

4. **Asymptotic inversion**
   - power-law inverse lemma;
   - exponential-tail inverse lemma;
   - endpoint ratio calculations.

5. **Real-support interpolation**
   - exponential spacing representation;
   - almost-sure continuity in real support;
   - joint convexity of $`L`$;
   - strict concavity of $`b_M`$;
   - log-concave measure theorem;
   - positive-measure shell.

6. **Discrete phase assembly**
   - strict concavity of the leading coefficient;
   - adjacent tie globality;
   - ordered crossings;
   - unique interior phases;
   - boundary equality cases;
   - conversion through the active-uniform theorem.

The principal formalization risk is not an apparent mathematical gap; it is library support for Prékopa/log-concave measures and for asymptotic inverse lemmas.

---

## Final conclusion

Paper I-B is mathematically credible as written. The global Gamma/MDS support staircase, pairwise crossing classification, logarithmic-support concavity, transversality, non-reentry, no-skipping result, and full allocation equality cases all survive independent reconstruction.

The recommended changes are localized proof-explication improvements. No theorem needs to be weakened, and no support or allocation equality case needs to be removed.
