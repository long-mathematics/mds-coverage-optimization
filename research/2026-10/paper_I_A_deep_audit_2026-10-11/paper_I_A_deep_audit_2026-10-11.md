# Deep audit of Paper I-A: allocation theorem

**Paper:** *Optimal Allocations for Gamma Completion and MDS Recovery*  
**Repository:** `long-mathematics/mds-coverage-optimization`  
**Commit audited:** `471e88fbf383095f79b5884717b20c676a3fd18b`  
**Date:** October 11, 2026  
**Scope:** Mixed Gamma tail ratios, marginal-ratio geometry, pair-shadow ordering, structured variations, shape boundaries, common-response criterion, and all allocation equality cases.

This is an independent mathematical audit of the current analytic manuscript. It is not a proof-assistant certification, an external referee report, or a novelty determination. The accompanying computations are supplementary finite checks; the conclusions below are based on the analytic reconstruction.

## Verdict

Paper I-A passes this deep audit.

I found:

| Classification | Count |
|---|---:|
| Fatal or major proof defects | 0 |
| Principal statements requiring weakening | 0 |
| Equality cases requiring correction | 0 |
| Local clarity/formalization improvements recommended | 4 |
| Optional structural refactor for formalization | 1 |

The complete Gamma active-uniform theorem is supported for all positive common shapes, including:

- every-maximizer active-uniformity for shape greater than one;
- the full finite support comparison;
- unique full uniformity for shape below one;
- unique full uniformity at shape one when `k >= 2`;
- the constant-objective exception at shape one and `k = 1`;
- exact one-point support for shape greater than one and `k = 1`;
- unique full uniformity for `k = n` at every positive shape.

The common-response criterion is also valid under its stated hypotheses.

---

## 1. Dependency structure reconstructed

The allocation proof has the following independent modules.

1. Gamma integral representations for the upper and lower tail-to-density ratios:
   ```math
   P(z)=\frac{1-F_\tau(z)}{g_\tau(z)},\qquad
   Q(z)=\frac{F_\tau(z)}{g_\tau(z)}.
   ```
2. Riccati equations for their logarithmic elasticities
   ```math
   \eta=-zP'/P,\qquad \zeta=zQ'/Q.
   ```
3. The mixed inequality
   ```math
   \frac{3m}{5}<\eta\zeta\lt m,\qquad m=\tau-1>0.
   ```
4. Strict decrease of
   ```math
   L_1=\frac{-P'}{Q'}
   ```
   and strict increase of
   ```math
   L_2=\frac{(-P')Q^2}{Q'P^2}.
   ```
5. Pivotal-probability and pair-shadow equations.
6. Strict unimodality of
   ```math
   L_\alpha(x)=\frac{g_\tau(x)}{1-\alpha F_\tau(x)}
   ```
   and monotonicity of its peak in the shadow parameter.
7. Log-concavity of Poisson-binomial masses and monotonicity of pair shadows.
8. Exclusion of three active levels.
9. Exclusion of repeated small coordinates by a balanced split.
10. Exclusion of the remaining one-small pattern by two Cauchy mean-value comparisons and a feasible second derivative.
11. Separate boundary arguments for `0 < tau < 1` and `tau = 1`.
12. A generic common-response version of modules 5–10, supplemented by log-concavity and two slope hypotheses.

No step uses the support-staircase theorem or Paper II.

---

## 2. Gamma integral identities and derivative signs

Put $`m=\tau-1`$. Direct changes of variables give
```math
P(z)=\int_0^\infty e^{-u}(1+u/z)^m\,du,
```
and
```math
Q(z)=z\int_0^1e^{zv}(1-v)^m\,dv.
```

These identities are correct for every $`m>-1`$. Local differentiation under the integral is justified by exponential domination.

For $`m>0`$:

- $`P'<0`$;
- $`P''>0`$;
- $`Q'>0`$;
- $`Q''>0`$.

The displayed second derivative
```math
\frac{d^2}{dz^2}(1+u/z)^m
=
\frac{mu}{z^3}(1+u/z)^{m-2}
\left(2+(m+1)u/z\right)
```
is correct and strictly positive for $`u>0`$.

Differentiating $`P=(1-F)/g`$ and $`Q=F/g`$, with $`g'/g=m/z-1`$, gives
```math
zP'=(z-m)P-z,\qquad
zQ'=(z-m)Q+z.
```

Consequently
```math
z\eta'=\eta^2+(z-m+1)\eta-m,
```
and
```math
z\zeta'=-\zeta^2+(z-m+1)\zeta+m.
```

I independently verified both equations symbolically.

**Assessment:** correct.

---

## 3. Mixed Gamma tail-ratio bound

Let
```math
W=\eta\zeta,\qquad \Delta=\zeta-\eta,\qquad h=z-m+1.
```

The Riccati equations imply
```math
zW'=2hW-(W+m)\Delta,
```
and
```math
z\Delta'=-\Delta^2-2W+h\Delta+2m.
```

At a critical point of $`W`$,
```math
\Delta=\frac{2hW}{W+m}.
```

Differentiating the first equation before imposing criticality, and then substituting the second equation and the critical relation, gives
```math
\frac{z^2W''}{2W}
=
z-\left(\frac{m^2}{W}-W\right)
-\frac{m-W}{m+W}(z-m+1)^2.
```

This identity is exact; I re-derived it independently.

### Lower bound

If $`W\le3m/5`$, then
```math
\frac{m^2}{W}-W\ge\frac{16m}{15},
\qquad
\frac{m-W}{m+W}\ge\frac14.
```

Hence, at a critical point at such a level,
```math
\frac{z^2W''}{2W}
\le
-\frac{(z-m-1)^2}{4}-\frac m{15}<0.
```

The endpoint limits are
```math
W(z)\to m\quad(z\downarrow0),
\qquad
W(z)\to m\quad(z\to\infty).
```

Therefore reaching $`3m/5`$ or less would force an interior minimum at which $`W''\ge0`$, contradicting the strict negative bound.

The endpoint claims are correct:

- as $`z\downarrow0`$,

  $`\displaystyle P(z)\sim\Gamma(m+1)z^{-m},\qquad Q(z)\sim z/(m+1),`$

  so $`\eta\to m`$, $`\zeta\to1`$;

- as $`z\to\infty`$,

  $`\displaystyle P(z)=1+m/z+O(z^{-2}),`$

  so

  $`\displaystyle \eta=m/z+O(z^{-2});`$

  and the exact identity

  $`\displaystyle \zeta=z-m+z/Q`$

  gives $`\zeta=z-m+o(1)`$.

### Upper bound

Under the tilted probability law proportional to
```math
e^{-u}(1+u/z)^m,
```
with $`V=u/(z+u)`$,
```math
\eta=m\,\mathbb E[V],
```
and
```math
z\eta'
=
-m\mathbb E[V(1-V)]-m^2\mathop{\mathrm{Var}}\nolimits(V)<0.
```

Under the law proportional to
```math
e^{zv}(1-v)^m,\qquad 0\lt v<1,
```
one has
```math
\zeta=1+z\mathbb E[v],
\qquad
\zeta'=\mathbb E[v]+z\mathop{\mathrm{Var}}\nolimits(v)>0.
```

The Riccati equations therefore give
```math
h<\frac m\eta-\eta,
\qquad
h>\zeta-\frac m\zeta.
```

Combining and multiplying by $`\eta\zeta>0`$ yields
```math
\eta\zeta\lt m.
```

**Assessment:** complete and correct.

The proof is notably stronger than required for the later slope argument: that argument only needs $`\eta\zeta>m/2`$, while the manuscript proves $`3m/5`$.

---

## 4. Slope monotonicities

For
```math
L_1=\frac{-P'}{Q'},
```
the numerator is positive and strictly decreasing, while the denominator is positive and strictly increasing. Thus $`L_1`$ is strictly decreasing.

Also
```math
L_2=\frac{\eta}{\zeta}\frac QP.
```

Logarithmic differentiation gives the exact identity
```math
z(\log L_2)'
=
(\eta+\zeta)\left(2-\frac m{\eta\zeta}\right).
```

The mixed lower bound implies
```math
2-\frac m{\eta\zeta}>\frac13,
```
so $`L_2`$ is strictly increasing.

I independently verified the logarithmic derivative identity symbolically.

**Assessment:** correct.

---

## 5. Endpoint faces

### Shape greater than one, `k = 1`

Since $`P'<0`$, the hazard
```math
h=\frac g{1-F}=\frac1P
```
is strictly increasing.

For $`x,y>0`$,
```math
\int_x^{x+y}h(t)\,dt>\int_0^y h(t)\,dt.
```

Thus
```math
1-F(x+y)<(1-F(x))(1-F(y)).
```

Merging any two positive allocations strictly increases the at-least-one-success probability. Hence the complete set of maximizers consists of the one-point allocations and their permutations.

### `k = q`

Since $`Q'>0`$,
```math
(\log F)'=\frac gF=\frac1Q
```
is strictly decreasing. Thus $`\log F`$ is strictly concave on $`(0,\infty)`$, and
```math
\prod_iF(\lambda_i)\le F(M/q)^q
```
with equality only at the barycenter. Boundary allocations have zero product.

**Assessment:** both endpoint classifications and their equality cases are correct.

---

## 6. Pivotal derivatives and pair-shadow reduction

Conditioning on $`B_i`$ gives
```math
\frac{\partial\mathcal S}{\partial\theta_i}
=
\Pr\!\left(\sum_{j\ne i}B_j=k-1\right).
```

Hence
```math
\frac{\partial\mathcal S}{\partial\lambda_i}
=
g_\tau(\lambda_i)R_i>0.
```

For a pair $`i,j`$, let
```math
\beta=\Pr(Z_{ij}=k-1),\qquad
\gamma=\Pr(Z_{ij}=k-2),
\qquad
\alpha=1-\gamma/\beta.
```

On a positive intermediate face, both masses are positive and $`\alpha<1`$. The pair-dependent part of the objective is
```math
\beta\,[F_i+F_j-\alpha F_iF_j].
```

At stationarity,
```math
\frac{g_i}{1-\alpha F_i}
=
\frac{g_j}{1-\alpha F_j}.
```

All conditioning identities, signs, and denominator conditions check out.

**Assessment:** correct.

---

## 7. Marginal-ratio geometry

Set
```math
L_\alpha(x)=\frac{g(x)}{1-\alpha F(x)},
\qquad
u=\frac{g'}g=\frac mx-1,
\qquad
D=1-\alpha F.
```

The derivative has the sign of
```math
N_\alpha=uD+\alpha g.
```

The cancellation
```math
N_\alpha'=u'D=-\frac m{x^2}D<0
```
is exact.

Moreover,
```math
N_\alpha(0+)=+\infty,
\qquad
N_\alpha(\infty)=-(1-\alpha)<0.
```

Thus $`L_\alpha`$ is strictly unimodal.

At its unique critical point, $`N_\alpha=0`$, so
```math
u=-\frac{\alpha g}{D}.
```

Therefore
```math
\partial_\alpha N_\alpha
=
g-uF
=
\frac gD>0.
```

Since $`N_x<0`$, the implicit-function theorem gives
```math
x_*'(\alpha)>0.
```

At $`x=m`$, $`u=0`$, so
```math
N_\alpha(m)=\alpha g(m).
```

This proves
```math
x_*(\alpha)\lt m\ (\alpha<0),\qquad
x_*(0)=m,\qquad
x_*(\alpha)>m\ (0<\alpha<1).
```

**Assessment:** correct. The use of $`N_\alpha=0`$ in the identity $`\partial_\alpha N_\alpha=g/D`$ should be made explicit for formalization, but it is already implicit in “at the critical point.”

---

## 8. Pair-shadow ordering

For a Poisson-binomial variable $`W`$ with masses $`p_j`$, define
```math
\beta(\theta)=(1-\theta)p_{k-1}+\theta p_{k-2},
```
```math
\gamma(\theta)=(1-\theta)p_{k-2}+\theta p_{k-3}.
```

Then
```math
\frac{d}{d\theta}
\left(1-\frac{\gamma}{\beta}\right)
=
\frac{p_{k-2}^2-p_{k-1}p_{k-3}}{\beta^2}.
```

The probability-generating polynomial of a Poisson-binomial law has only real nonpositive zeros. Newton's inequalities imply ordinary log-concavity:
```math
p_j^2\ge p_{j-1}p_{j+1}.
```

Thus the shadow parameter is nondecreasing in the inserted Bernoulli parameter.

The result remains valid for degenerate empty shadows under the convention of extending masses by zero; in the manuscript's applications, positivity of all active Bernoulli parameters makes the required denominator strictly positive.

**Assessment:** correct.

---

## 9. Exclusion of three active levels

Suppose
```math
x_1\lt x_2\lt x_3.
```

Stationarity for pairs $`12`$ and $`23`$, together with strict unimodality, gives
```math
x_1\lt x_*(\alpha_{12})\lt x_2
<
x_*(\alpha_{23})\lt x_3.
```

The `12` shadow inserts the larger Bernoulli parameter $`F(x_3)`$, whereas the `23` shadow inserts $`F(x_1)`$. Pair-shadow ordering gives
```math
\alpha_{12}\ge\alpha_{23}.
```

Since $`x_*(\alpha)`$ strictly increases,
```math
x_*(\alpha_{12})\ge x_*(\alpha_{23}),
```
contradicting the displayed strict order.

**Assessment:** correct, including the case of equality between the two shadow parameters.

---

## 10. Repeated-small-coordinate variation

Assume an interior local maximum has two values $`x\lt y`$, and at least two coordinates equal $`x`$.

For an `xy` pair, stationarity forces
```math
x\lt x_*(\alpha_{xy})\lt y.
```

The shadow of an `xx` pair is obtained from the shadow of an `xy` pair by replacing one small Bernoulli parameter with a larger one. Therefore
```math
\alpha_{xx}\ge\alpha_{xy},
```
and hence
```math
x_*(\alpha_{xx})>x.
```

Thus
```math
L_{\alpha_{xx}}'(x)>0.
```

Splitting two small coordinates as $`x+\varepsilon,x-\varepsilon`$ gives second derivative
```math
2\beta_{xx}\left[
g'(x)(1-\alpha_{xx}F(x))
+\alpha_{xx}g(x)^2
\right].
```

The bracket equals
```math
(1-\alpha_{xx}F(x))^2L_{\alpha_{xx}}'(x)>0.
```

This feasible variation increases the objective to second order, contradicting local maximality.

Therefore the smaller level occurs exactly once.

**Assessment:** complete and correct.

---

## 11. One-small structured variation

At
```math
(x,y,\ldots,y),\qquad 0\lt x\lt y,
```
put
```math
a=\frac{q-k}{q-1},
\qquad
b=\frac{k-1}{q-1},
```
and
```math
K(x,y)
=
a\frac{P(x)}{P(y)}
+b\frac{Q(x)}{Q(y)}-1.
```

The ratio of the large-coordinate derivative to the small-coordinate derivative is
```math
\frac{D_y}{D_x}=1+K.
```

Thus stationarity is $`K=0`$.

Write
```math
U=\frac{P(x)}{P(y)}>1,
\qquad
V=\frac{Q(x)}{Q(y)}<1,
```
and
```math
S=\frac{P(x)-P(y)}{Q(y)-Q(x)}.
```

The stationary equation gives
```math
\frac ba
=
\frac{U-1}{1-V}
=
S\frac{Q(y)}{P(y)}.
```

Cauchy's mean-value theorem applied to $`P,Q`$ gives
```math
S=L_1(\xi)\lt L_1(x).
```

Applied to $`1/P,-1/Q`$, it gives
```math
S\frac{Q(x)Q(y)}{P(x)P(y)}
=
L_2(\widetilde\xi)\lt L_2(y).
```

These inequalities are exactly equivalent to
```math
aU\eta(x)>bV\zeta(x),
\qquad
aU\eta(y)>bV\zeta(y).
```

Consequently,
```math
K_x<0,\qquad K_y>0.
```

On the feasible equal-large path
```math
y=\frac{M-x}{q-1},
```
the objective satisfies
```math
G'=D_x-D_y=-D_xK.
```

At stationarity,
```math
G''
=
-D_x\left(K_x-\frac{K_y}{q-1}\right)>0.
```

Hence the asymmetric one-small stationary point is a strict local minimum along this feasible path and cannot be a local maximum of the full face.

I independently checked all sign directions and the two Cauchy ratios.

**Assessment:** correct. This is the most delicate structural step after the mixed tail-ratio lemma, and it survives a line-by-line derivation.

---

## 12. Completion for shape greater than one

A global maximizer exists by compactness and continuity. A support smaller than $`k`$ has zero success probability, while a uniform $`k`$-point allocation has positive success probability.

On the positive support of a maximizer, the point is an interior local maximum.

- `k = 1` is the one-point endpoint case.
- `k = q` is the all-success endpoint case.
- For `2 <= k <= q-1`, three levels are impossible; a two-level local maximum would be one-small; one-small is impossible.

Thus every global maximizer is uniform on its positive support.

Conversely, every active-uniform support attaining the finite support maximum is a global maximizer. This proves the complete equality classification, not merely existence of one active-uniform optimum.

**Assessment:** correct.

---

## 13. Shape below one

Let $`-1\lt m<0`$.

The integral representation gives $`P'>0`$, while
```math
g'=g(m/x-1)<0.
```

Hence the hazard $`1/P`$ is strictly decreasing, which is equivalent to
```math
g'(1-F)+g^2<0.
```

For $`\alpha<1`$,
```math
L_\alpha'
=
\frac{g'(1-\alpha F)+\alpha g^2}{(1-\alpha F)^2}.
```

- If $`\alpha\le0`$, both numerator terms are nonpositive and the first is strict.
- If $`0<\alpha<1`$,

  $`\displaystyle g'(1-\alpha F)+\alpha g^2 = (1-\alpha)g' +\alpha[g'(1-F)+g^2]<0.`$

Thus every $`L_\alpha`$ is strictly decreasing.

The pair equations force equality of all positive coordinates for intermediate $`k`$. For `k = 1`, equality of active derivatives is equality of the strictly decreasing hazards, again forcing equality. For `k = q`, the endpoint product argument applies.

A boundary allocation cannot maximize. If a zero coordinate is activated with mass $`\varepsilon`$, then
```math
F_\tau(\varepsilon)
=
\frac{\varepsilon^\tau}{\Gamma(\tau+1)}
(1+O(\varepsilon)).
```

Its pivotal coefficient tends to a strictly positive number. Removing the same mass from a fixed positive donor causes an $`O(\varepsilon)`$ loss. Since
```math
\varepsilon=o(\varepsilon^\tau)
\qquad(0<\tau<1),
```
the net change is positive for sufficiently small $`\varepsilon`$.

Therefore every maximizer has full support, and the stationary equations make it uniquely uniform.

**Assessment:** correct. The perturbation should eventually be written as an explicit multi-affine expansion for formalization, but the stated order comparison is mathematically sufficient.

---

## 14. Shape one

For `k = 1`,
```math
1-\prod_i e^{-\lambda_i}=1-e^{-M},
```
so every allocation ties.

For `k >= 2`,
```math
L_\alpha(x)
=
\frac{e^{-x}}{1-\alpha+\alpha e^{-x}}
```
is strictly decreasing for every $`\alpha<1`$. Thus any maximizing positive face must be uniform.

Suppose that uniform face has support $`q\lt n`$, and put
```math
p=1-e^{-M/q}.
```

The derivative from activating a zero coordinate is
```math
\Pr(\mathop{\mathrm{Bin}}\nolimits(q,p)=k-1).
```

The donor derivative is
```math
(1-p)\Pr(\mathop{\mathrm{Bin}}\nolimits(q-1,p)=k-1).
```

Their ratio is
```math
\frac{\binom q{k-1}}{\binom{q-1}{k-1}}
=
\frac q{q-k+1}>1.
```

Thus the boundary face can be improved. Full support is necessary, and the stationary equations make full uniformity unique.

**Assessment:** correct, including `q = k`, `k = n`, and the constant `k = 1` exception.

---

## 15. Common-response criterion

The criterion assumes:

- $`F(0)=0`$, $`F(\infty)=1`$;
- a positive $`C^2`$ density $`g`$;
- $`g(0+)=g(\infty)=0`$;
- strict log-concavity of $`g`$;
- strict decrease of $`L_1`$;
- strict increase of $`L_2`$.

### Tail-ratio signs

With
```math
u=(\log g)',
```
one has
```math
P'=-1-uP,\qquad Q'=1-uQ.
```

Strict log-concavity gives tangent-line bounds.

- If $`u(x)<0`$,

  $`\displaystyle P(x)<-\frac1{u(x)},`$

  so $`P'(x)<0`$.
- If $`u(x)>0`$,

  $`\displaystyle Q(x)<\frac1{u(x)},`$

  so $`Q'(x)>0`$.

The remaining signs of $`u`$ are immediate. Hence
```math
P'<0,\qquad Q'>0.
```

This gives an increasing hazard and a decreasing reverse hazard. Therefore the `k = 1` and `k = n` endpoint classifications hold exactly as stated.

### Generic marginal ratio

For
```math
D_\alpha=1-\alpha F,\qquad
N_\alpha=uD_\alpha+\alpha g,
```
one has
```math
N_\alpha'=u'D_\alpha<0.
```

Since $`L_\alpha=g/D_\alpha`$ is positive and tends to zero at both endpoints, it has a unique interior maximum.

At the critical point,
```math
\partial_\alpha N_\alpha
=
g-uF
=
g/D_\alpha>0,
```
where the last equality uses $`N_\alpha=0`$.

Thus the peak increases strictly with $`\alpha`$.

### Structural reuse

The pivotal identities, pair-shadow ordering, no-three-level argument, balanced split, and one-small binomial coefficient calculation are response-independent once $`F'>0`$. The two explicit slope hypotheses give exactly the final Cauchy inequalities needed for
```math
K_x<0\lt K_y.
```

Therefore no asymmetric interior local maximum exists.

Compactness and restriction to the positive support finish the active-uniform classification.

**Assessment:** the criterion is valid and noncircular. Its proof correctly separates:

- consequences of strict log-concavity;
- Bernoulli-shadow algebra;
- the two additional slope hypotheses.

The final sentence also correctly limits the theorem to a common response and an unweighted budget.

---

## 16. Equality-case audit

| Regime | Complete maximizing set |
|---|---|
| $`\tau>1,\ k=1`$ | One positive coordinate equal to $`M`$, with arbitrary coordinate choice |
| $`\tau>1,\ 2\le k\lt n`$ | Permutations of active-uniform vectors for every maximizing support size |
| $`\tau>1,\ k=n`$ | Full uniformity, uniquely |
| $`0<\tau<1`$, every $`k`$ | Full uniformity, uniquely |
| $`\tau=1,\ k=1`$ | Every allocation |
| $`\tau=1,\ k\ge2`$ | Full uniformity, uniquely |
| Common-response criterion, $`k=1`$ | One-point allocations and permutations |
| Common-response criterion, $`k=n`$ | Full uniformity, uniquely |
| Common-response criterion, intermediate $`k`$ | Active-uniform permutations for every support attaining the finite maximum |

All overlaps, including $`n=k=1`$, are consistent.

---

## 17. Recommended localized improvements

No theorem needs weakening. I recommend four clarity/formalization edits.

### 1. Make the mixed-inequality parameterization literal

The subsection first fixes $`\tau`$ and writes $`m=\tau-1`$, but the lemma then says “for every real $`m>0`$” using unsubscripted $`\eta,\zeta`$.

Prefer either:

> For every $`\tau>1`$, with $`m=\tau-1`$, ...

or define $`P_m,Q_m,\eta_m,\zeta_m`$ explicitly.

### 2. Expand the endpoint asymptotic justification

Add two sentences:

- derive $`P(z)=1+m/z+O(z^{-2})`$ by splitting the exponential integral and applying Taylor expansion;
- use

  $`\displaystyle \zeta=z-m+z/Q`$

  and $`z/Q=zg/F=o(1)`$.

This makes the compactness/minimum argument ready for formalization.

### 3. Make the boundary perturbations explicit

For `0 < tau < 1`, write the multi-affine expansion
```math
\mathcal S(\lambda+\varepsilon e_{\rm new}-\varepsilon e_{\rm donor})
-\mathcal S(\lambda)
=
\frac{R_{\rm new}}{\Gamma(\tau+1)}\varepsilon^\tau
+O(\varepsilon),
```
with $`R_{\rm new}>0`$.

For `tau = 1`, explicitly call the displayed comparison the first directional derivative.

### 4. State the Newton factor

For formalization, include the normalized Newton inequality and its implication:
```math
\left(\frac{p_j}{\binom rj}\right)^2
\ge
\frac{p_{j-1}}{\binom r{j-1}}
\frac{p_{j+1}}{\binom r{j+1}}
\Longrightarrow
p_j^2\ge p_{j-1}p_{j+1}.
```

### Optional structural refactor

The common-response proof reuses Gamma-labelled lemmas after observing that their proofs are response-independent. This is mathematically valid, but eventual Lean work would benefit from extracting generic Bernoulli-shadow lemmas parameterized by $`F`$ and $`g`$, with Gamma as an instance.

---

## 18. Independent diagnostics

The accompanying script did not import repository code.

It completed:

- 8 exact symbolic identities;
- 3,000 high-precision mixed tail-ratio tests;
- 81 marginal-peak roots across nine $`m`$-values and nine shadow parameters;
- 55,000 Poisson-binomial log-concavity numerators;
- 2,739 asymmetric one-small stationary roots;
- 1,280,000 random allocation evaluations across 640 parameter cases;
- 825 finite shape-below-one boundary activations;
- 84 shape-one boundary directional derivatives.

No diagnostic failed.

The smallest sampled value of
```math
\eta\zeta/m
```
was approximately
```math
0.6321467569820995,
```
above the proved $`3/5`$ bound. The largest was within $`9\times10^{-15}`$ of one from below.

The largest sampled random-allocation excess over the claimed active-uniform maximum was
```math
4.44\times10^{-16},
```
consistent with floating-point rounding.

These computations are stress evidence only and do not prove the theorems.

---

## Final assessment

The Paper I-A allocation theorem is supported by a complete analytic proof.

The two most delicate arguments both check independently:

1. the Riccati minimum argument establishing the mixed Gamma product bound;
2. the double-Cauchy feasible second variation excluding the one-small branch.

The shape transitions at and below one are correctly separated and have the claimed equality classifications. The common-response criterion is valid under its stated assumptions and does not import any hidden Gamma identity into its final argument.

No headline result should be withdrawn or weakened. The recommended edits are clarity and formalization improvements, not repairs to mathematical validity.
