# Pivotal exponential-tilt rigidity and fixed-read active-uniformity

**Research handoff — October 11, 2026**  
**Research context:** Christopher D. Long; [MDS Coverage Optimization](https://github.com/long-mathematics/mds-coverage-optimization).  
**Purpose:** Supply a fresh AI research context with the mathematical statements, a self-contained proof, the underlying transferable mechanism, its applications to Papers I and II, exact boundary cases, remaining conjectures, and a prioritized follow-up agenda.

> **Status discipline.** The theorem and calculations below have been checked by direct mathematical argument within the conversation, but have **not** been independently peer-reviewed or formally verified in Lean. A systematic prior-art search has **not** been completed. Statements labeled **proved** follow from the supplied proof; statements labeled **open**, **conjectural**, or **possible transfer** must not be reported as proved. The manuscripts have **not** been edited or merged as part of this handoff. Do not import an earlier unsupported claim of “776 computational checks” as an established experiment.

## 1. One-paragraph executive summary

For fixed-read occupancy counts $C\sim\mathrm{Multinomial}(m;p)$, let $`R_t(C)=\#\{i:C_i\ge t\}`$ count cells recovered at common threshold $t$. The threshold $t=1$ is the classical distinct-outcomes problem: Wong and Yue (1973) proved Schur-concavity of every tail probability, and the same coordinate-swap identity used below gives a particularly sharp first-order proof, including strict derivative ordering on every feasible face and uniqueness of full uniformity. For $t\ge2$, full uniformity can fail, but a short stationarity-plus-curvature argument establishes that **every optimizer of $\mathbb E[\psi(R_t)]$ is uniform on its positive support**, for any nondecreasing utility $\psi$, as soon as some *feasible, positively rewarded* recovery level $k\ge2$ exists. It generalizes exact multinomial MDS success ($`\psi(r)=\mathbf1_{\{r\ge k\}}`$), gives the exact fixed-read terminal-cloud optimizer for Paper II ($\psi(r)=r$), controls higher factorial moments, yields an exact local-stability test for every active-uniform candidate, and gives a stochastic lower envelope for the full collection time. The higher-threshold mechanism can be read either probabilistically, through **positive pivotal measures + swap-induced exponential tilts + conserved conditional row sums**, or algebraically, through **homogeneity + a tilted-variance Hessian identity + a minimum-block overdispersion contradiction**. The first feasible support is uniquely determined, and there is an explicit sufficient finite-read criterion for eventual full support. What remains open is the middle discrete staircase: pairwise single crossings, adjacent global transitions, and no re-entry.

## 2. The classical threshold $t=1$: one-sided pivotal tilt

The case $t=1$ is qualitatively easier and should be separated from the higher-threshold theorem. Here

```math
R_1(C)=\#\{i:C_i\ge1\}
```

is the number of distinct observed cells. Wong and Yue proved that, for every $k$, the tail probability $\Pr(R_1\ge k)$ is Schur-concave in the sampling distribution; see C. K. Wong and P. C. Yue, *A majorization theorem for the number of distinct outcomes in $`n`$ independent trials*, **Discrete Mathematics 6** (1973), 391--398, DOI: 10.1016/0012-365X(73)90070-8. The swap calculation underlying the present $t\ge2$ proof gives a short self-contained route to the classical result and, more precisely, a strict first-order ordering.

### Theorem 0 — $t=1$ strict differential ordering and full uniformity (**classical conclusion; swap proof**)

Let

```math
C\sim\mathrm{Multinomial}(m;p),\qquad
R_1(C)=\#\{i:C_i\ge1\},
```

and, for $2\le k\le n$ and $m\ge k$, define

$$
F_k(p)=\Pr_p(R_1(C)\ge k).
$$

Then:

1. On the relative interior of any face of support size $q\ge k$,

```math
p_i\lt p_j\quad\Longrightarrow\quad\partial_iF_k>\partial_jF_k.
```

Hence the barycenter is the only stationary point of that face.

2. $F_k$ is Schur-concave on $\Delta_n$.

3. The unique global maximizer is the full uniform distribution

$$
\boxed{p=(1/n,\ldots,1/n).}
$$

#### Swap proof

Let $X\sim\mathrm{Multinomial}(m-1;p)$. Adding one read to cell $i$ increases the distinct-count tail exactly when $X_i=0$ and $R_1(X)=k-1$. Put

```math
E_i=\{R_1(X)=k-1,\ X_i=0\},\qquad
J_i=\Pr(E_i).
```

Differentiating the degree-$`m`$ multinomial polynomial gives

$$
\partial_iF_k=m(A+J_i),
$$

where $A=\Pr(R_1(X)\ge k)$ is independent of $i$. Fix $0<p_i<p_j$ and write $\rho=p_i/p_j<1$. Swapping coordinates $i,j$ maps $E_i$ onto $E_j$ and multiplies the probability of a configuration $x\in E_i$ by $\rho^{x_j}$. Therefore

$$
J_j
=\mathbb E\left[\mathbf1_{E_i}\rho^{X_j}\right],
$$

and hence the exact difference identity is

$$
\boxed{
J_i-J_j
=\mathbb E\left[\mathbf1_{E_i}(1-\rho^{X_j})\right].
}
$$

The integrand is nonnegative. It is positive with positive probability because $q\ge k$, $k\ge2$, and $m-1\ge k-1$ permit a configuration in $E_i$ for which $j$ is one of the $k-1$ occupied cells, so $X_j\ge1$. Thus $J_i>J_j$ and $\partial_iF_k>\partial_jF_k$. The Schur--Ostrowski criterion yields Schur-concavity. Finally, no proper-support maximizer can survive: if an occupied cell $j$ transfers infinitesimal mass to an empty cell $i$, then $X_i=0$ surely and the activation slope is

$$
m(J_i-J_j)=m\Pr(R_1(X)=k-1,\ X_j\ge1)>0.
$$

Therefore the unique global maximizer has full support, and strict derivative ordering forces it to be uniform.

### Monotone-utility extension for $t=1$ (**proved; attainable-level qualification required**)

Let $`h:\{0,1,\ldots,n\}\to\mathbb R`$ be nondecreasing and write

$$
d_s=h(s)-h(s-1)\ge0.
$$

For $m\ge1$, define the first positively rewarded **attainable** higher distinct-count level

```math
k_0=\min\{s:2\le s\le\min(m,n),\ d_s>0\},
```

when this set is nonempty. For

$$
F_h(p)=\mathbb E_p[h(R_1(C))],
$$

the same differentiation gives

```math
\partial_iF_h=m(A+J_i),\qquad
J_i=\mathbb E\left[\mathbf1_{\{X_i=0\}}d_{R_1(X)+1}\right].
```

If $0<p_i<p_j$ and $\rho=p_i/p_j$, swapping $i,j$ yields

```math
\boxed{
J_i-J_j
=\mathbb E\left[
\mathbf1_{\{X_i=0\}}d_{R_1(X)+1}(1-\rho^{X_j})
\right]\ge0.
}
```

Thus every nondecreasing utility of the number of distinct outcomes is Schur-concave. If $k_0$ exists, then on every $q$-face with $q\ge k_0$ the inequality is strict whenever $p_i<p_j$: choose a positive-mass configuration with exactly $k_0-1$ occupied cells, including $j$, and with $i$ empty. Consequently full uniformity is the unique global maximizer. If $k_0$ does not exist, then all positive utility increments at levels $2,\ldots,\min(m,n)$ vanish, while $R_1(C)\ge1$ surely for $m\ge1$; hence $F_h$ is constant on the simplex. For $m=0$, $R_1=0$ identically.

Equivalently, for $m\ge1$,

$$
\mathbb E[h(R_1)]
=h(1)+\sum_{s=2}^{\min(m,n)}d_s\Pr(R_1\ge s),
$$

so the multilevel Schur-concavity also follows directly from the Wong--Yue tail theorem. The swap proof adds the strict derivative and equality information that makes the contrast with $t\ge2$ transparent.

### Why $t=1$ and $t\ge2$ differ

At $t=1$ the swap exponent is $X_j\ge0$, so the pivotal tilt is one-sided and unequal coordinates are ruled out already at first order. At $t\ge2$ the corresponding exponent is

$$
X_j-(t-1),
$$

which can take both signs. The swap normalization can therefore hold at unequal coordinates, and the higher-threshold proof needs the conditional log-MGF sign rule together with the conserved-row-sum Hessian contradiction. Conceptually:

$$
\boxed{t=1:\ \text{one-sided pivot}\Rightarrow\text{Schur concavity}\Rightarrow q=n,}
$$

whereas

$$
\boxed{t\ge2:\ \text{two-sided pivot}\Rightarrow\text{stationary tilt + curvature}\Rightarrow\text{active uniformity with optimized }q.}
$$

## 3. Definitions, scope, and higher-threshold theorem

Let $n\ge2$, $t\ge2$, $m\in\mathbb Z_{\ge0}$, and

```math
\Delta_n=\{p=(p_1,\ldots,p_n):p_i\ge0,\ \sum_{i=1}^n p_i=1\},
\qquad
C\sim\mathrm{Multinomial}(m;p).
```

Set

```math
R(C)=\sum_{i=1}^n\mathbf1_{\{C_i\ge t\}},
\qquad
F_\psi(p)=\mathbb E_p[\psi(R(C))].
```

The reward $`\psi:\{0,1,\ldots,n\}\to\mathbb R`$ is **nondecreasing**; write

$$
d_j=\psi(j)-\psi(j-1)\ge0\quad (1\le j\le n).
$$

Define the *first feasible higher-recovery reward level*

```math
k_0=\min\{j\in\{2,\ldots,n\}:jt\le m\ \text{and}\ d_j>0\},
```

provided the set is nonempty. Write $u_q=(1/q,\ldots,1/q,0,\ldots,0)$, with $q$ positive coordinates.

### Theorem A — monotone-utility active-uniformity (**proved**)

If $k_0$ exists, then **every global maximizer** of $F_\psi$ on $\Delta_n$ is a permutation of $u_q$ for some $q\ge k_0$. In particular,

$$
\boxed{\max_{p\in\Delta_n}F_\psi(p)=\max_{k_0\le q\le n}F_\psi(u_q).}
$$

The global equality class consists **exactly** of permutations of $u_q$ for support sizes $q$ attaining the finite maximum on the right.

**Correct local statement:** On every positive-support face of size $q\ge k_0$, **any** relative-interior local maximizer, *if one exists*, must be that face's barycenter $u_q$. **It is not claimed that each barycenter is a local maximum.**

### Theorem B — all remaining monotone-utility cases (**proved**)

Suppose no feasible positive increment $d_j$ exists with $j\ge2$ (equivalently, $F_\psi$ depends, among attainable recovery counts, only on whether $R\ge1$).

* If $m<t$ or $d_1=0$, the objective is constant and every $p\in\Delta_n$ is a maximizer.
* If $m\ge t$ and $d_1>0$, the maximum is $\psi(1)$, and all maximizing allocations are **exactly** those whose positive support size $q$ satisfies

$$
\boxed{m>q(t-1).}
$$

The positive probabilities on such a support may be arbitrary: these are the **pigeonhole ties**. Higher utility increments at unattainable recovery counts do not affect the objective.

**In particular:** For the single-threshold MDS event $`\{R\ge k\}`$, $k\ge2$ and $m\ge kt$ imply active-uniformity. When $m<kt$, success is impossible and every allocation ties. For $k=1,m\ge t$, the pigeonhole classification applies and nonuniform ties exist.

## 4. Complete proof of Theorem A

It suffices to analyze the relative interior of a face with $q\ge k_0$ positive probabilities, relabeled $p_1,\ldots,p_q>0$, $\sum_i p_i=1$. On this face put $a=t-1$ and let $X\sim\mathrm{Multinomial}(m-1;p)$. The hypothesis $m\ge k_0t\ge2t$ ensures $m-1\ge0$.

### 4.1 Positive pivotal derivatives

Differentiating the degree-$`m`$ multinomial polynomial gives

```math
\partial_iF_\psi(p)=m\,\mathbb E[\psi(R(X+e_i))].
```

Adding a read to $i$ affects recovery only at $X_i=a$; the utility change is $d_{R(X)+1}$. Thus

```math
\partial_iF_\psi=m(A+J_i),\qquad
A=\mathbb E[\psi(R(X))],\qquad
J_i=\mathbb E[\mathbf1_{\{X_i=a\}}d_{R(X)+1}].\tag{4.1}
```

At a relative-interior stationary point, the Lagrange multiplier equations imply

$$
J_1=\cdots=J_q=:J.\tag{4.2}
$$

**Strict positivity:** $J_i>0$ on every such face. Choose $X_i=t-1$, choose $k_0-1$ other coordinates with at least $t$ observations, and put all remaining $m-k_0t\ge0$ observations in one of those recovered cells. This gives $R(X)=k_0-1$ and a term of weight $d_{k_0}>0$. Every selected configuration has positive multinomial mass.

At stationarity, define *probability measures*, not merely signed weights,

```math
Q_i(x)=\frac{\Pr_p(X=x)\,\mathbf1_{\{x_i=a\}}\,d_{R(x)+1}}{J},
\qquad
\mu_{ij}=\mathbb E_{Q_i}[X_j],\qquad
\alpha_{ij}=\mu_{ij}-a.\tag{4.3}
```

Then $\alpha_{ii}=0$ and the fixed-total constraint $\sum_jX_j=m-1$ gives identical row sums

$$
\boxed{\sum_{j=1}^q\alpha_{ij}=m-1-qa=:c\quad\text{for every }i.}\tag{4.4}
$$

### 4.2 Exact swap-tilt identity and strict sign rule

For distinct $i,j$ and a configuration $x$ with $x_i=a$, swap its $i,j$ coordinates, producing $\tau_{ij}x$. The pivotal weight $d_{R(x)+1}$ is unchanged, while

$$
\frac{\Pr_p(X=\tau_{ij}x)}{\Pr_p(X=x)}
=\left(\frac{p_i}{p_j}\right)^{x_j-a}.
$$

Since $\tau_{ij}$ exchanges the pivotal sets for $i,j$, at stationarity, with $\rho=p_i/p_j$,

$$
\boxed{\mathbb E_{Q_i}[\rho^{X_j-a}]=1.}\tag{4.5}
$$

Moreover, exponential tilting $Q_i$ by $\rho^{X_j-a}$ and then applying $\tau_{ij}$ gives exactly $Q_j$.

For $q>k_0$, the random variable $X_j-a$ is **nonconstant** under $Q_i$: use positive-weight configurations with $X_i=a$, $R(X)=k_0-1$, and either (i) $X_j=0$ with the $k_0-1$ recovered cells chosen among the other $q-2$ cells, or (ii) $X_j\ge t$ and $k_0-2$ other recovered cells. Both exist because $q>k_0$, and surplus observations can be placed in a recovered cell.

Suppose $p_i<p_j$, so $s=\log\rho<0$. The strictly convex function

$$
\Phi(u)=\log\mathbb E_{Q_i}[e^{u(X_j-a)}]
$$

satisfies $\Phi(s)=\Phi(0)=0$. Hence

$$
\Phi'(s)<0<\Phi'(0).
$$

The right derivative is $\alpha_{ij}$, and the tilted derivative is $\alpha_{ji}$. Thus

```math
\boxed{p_i\lt p_j\ \Longrightarrow\ \alpha_{ij}>0,\quad\alpha_{ji}<0\qquad(q>k_0).}\tag{4.6}
```

**Interpretation:** Conditioned on the *smaller* cell being one count short of recovery, a larger cell has conditional count above $t-1$; reversing the pivotal cell reverses the inequality. Equality of the two pivotal normalizers is what makes the two log-MGF zeros coincide.

### 4.3 The exact tangent Hessian

For every tangent direction $v\in\mathbb R^q$ with $\sum_iv_i=0$, (4.1) implies

$$
D_vF_\psi=m\sum_i v_iJ_i.
$$

The score of the degree-$`(m-1)`$ multinomial polynomial gives, at stationarity,

```math
D_vJ_i=J\,\mathbb E_{Q_i}\left[\sum_j\frac{X_jv_j}{p_j}\right].
```

Consequently

$$
\frac{D_v^2F_\psi}{mJ}
=\sum_{i,j}v_iv_j\frac{\mu_{ij}}{p_j}
=\boxed{\sum_{i,j}v_iv_j\frac{\alpha_{ij}}{p_j}},\tag{4.7}
$$

because the common $a$ term vanishes when $\sum_iv_i=0$.

### 4.4 Minimum-coordinate-block curvature contradiction

Suppose $q>k_0$ and a nonuniform relative-interior local maximum exists. Let $x=\min_i p_i$, $`I=\{i:p_i=x\}`$, $r=|I|$, and $\sigma=1-rx>0$. For distinct $i,h\in I$, permutation symmetry gives $\alpha_{ih}=\alpha_{hi}=:\alpha_0$.

If $r\ge2$, use $v=e_i-e_h$ in (4.7):

$$
\frac{D_v^2F_\psi}{mJ}=-\frac{2\alpha_0}{x}.
$$

A local maximum therefore requires $\alpha_0\ge0$; if $r=1$ the $\alpha_0$ term below is absent.

Choose a second tangent direction that increases all smallest coordinates equally while proportionally decreasing all others:

$$
v_i=\frac\sigma r\ (i\in I),\qquad v_j=-p_j\ (j\notin I).\tag{4.8}
$$

For $j\notin I$ write $\alpha_{jI}$ for the common value $\alpha_{ji}$, $i\in I$. Since $p_j>x$, (4.6) yields $\alpha_{jI}<0$. Substituting (4.8) into (4.7) and using the row-sum identity (4.4) **exactly cancels the terms involving $c$**:

$$
\boxed{
\frac{D_v^2F_\psi}{mJ}
=\frac1x\left[
\frac{\sigma(r-1)}r\alpha_0
-\sum_{j\notin I}p_j\alpha_{jI}
\right]>0.}\tag{4.9}
$$

This contradicts the second-order necessary condition for a local maximum. Crucially, ordinary pairwise smoothing is **not** required to improve the objective; the specially constructed *collective minimum-block direction* is what works.

### 4.5 Endpoint face $q=k_0$

The strict-convexity argument of Section 4.2 should **not** be invoked here: the pivotal conditional variable need not be nonconstant. Instead, if $X_i=t-1$, then $R(X)\ge1$, since $m\ge k_0t>k_0(t-1)$. Minimality of $k_0$ forces all positively weighted pivotal configurations to have $R(X)=k_0-1$: increments $d_2,\ldots,d_{k_0-1}$ vanish, and $R(X)\le k_0-1$.

Therefore **all other $k_0-1$ cells** must be recovered on the support of $Q_i$. In particular $X_j-a\ge1$ for $j\ne i$. If $p_i<p_j$, (4.5) becomes

$$
1=\mathbb E_{Q_i}[\rho^{X_j-a}]<1,
$$

an impossibility. Thus every stationary point on the $k_0$-face is uniform.

### 4.6 Excluding smaller supports and proving all equality cases

If the support has $q<k_0$, no rewarded second-or-higher recovery level is attainable, so $F_\psi(p)\le\psi(1)$. On any $k_0$-support, $R(C)\ge1$ almost surely (pigeonhole), and $R(C)=k_0$ occurs with positive probability; hence $F_\psi(p)>\psi(1)$ because $d_{k_0}>0$. Thus a global optimizer has support $q\ge k_0$, lies in that face's relative interior, and must be its barycenter. Since every $u_q$ is an admissible candidate, precisely those barycenters attaining the finite maximum, and their permutations, are all global maximizers. **QED.**

## 5. Why the local-maximizer wording needs care

**Incorrect or misleading:** “On every $q$-face, the only local maximum is the barycenter,” if read as asserting that the barycenter actually *is* a local maximum on every face.

**Correct:** “Every relative-interior local maximum on a $q$-face with $q\ge k_0$, if any, must be the barycenter.” This is *uniqueness conditional on existence*, not existence.

**Exact counterexample to existence:** Let $m=4$, $t=2$, and take $`\psi(r)=\mathbf1_{\{r\ge2\}}`$. Then

```math
F(p)=6\sum_{i\lt j}p_i^2p_j^2.
```

At the barycenter of a $q$-face,

$$
D_v^2F=\frac{12(q-3)}{q^2}\sum_{i=1}^qv_i^2\qquad(\sum_iv_i=0).
$$

For $q\ge4$ this is **strictly positive** in every nonzero tangent direction, so the barycenter is a strict *relative local minimum*, not a maximum. It remains a valid candidate in the finite global comparison, but need not win.

### 5.1 Exact quadratic stability of every active-uniform point (**proved**)

The preceding example is a special case of a general two-line calculation. At the barycenter $u_q$ of a $q$-face, permutation symmetry gives a common off-diagonal conditional deviation

$$
\alpha_{ij}=\alpha_q\qquad(i\ne j),
$$

while $\alpha_{ii}=0$. The row-sum identity (4.4) therefore forces

$$
\alpha_q=\frac{m-1-q(t-1)}{q-1}.
$$

Substituting into the exact tangent Hessian (4.7), and using $p_j=1/q$, gives for every tangent vector $v$ with $\sum_i v_i=0$,

```math
\boxed{
D_v^2F_\psi(u_q)
=-mJ\,\frac{q\,[m-1-q(t-1)]}{q-1}\,\lVert v\rVert_2^2.
}
```

Here $J>0$ under the hypotheses of Theorem A, so the sign is completely determined by $m-1-q(t-1)$:

* If $m-1>q(t-1)$, then $u_q$ is a **strict relative local maximum** on its face.
* If $m-1<q(t-1)$, then $u_q$ is a **strict relative local minimum** on its face.
* If $m-1=q(t-1)$, then the entire tangent Hessian vanishes. **Second order is silent; higher-order terms decide.**

The equality regime is genuinely degenerate. In the example $m=4$, $t=2$, $k=2$, $q=3$, writing

$$
p=\left(\frac13+x,\frac13+y,\frac13-x-y\right)
$$

gives

$$
F(p)-F(u_3)
=12xy(x+y)+6(x^2+xy+y^2)^2,
$$

so the cubic term changes sign: $u_3$ is a **degenerate saddle**, not a local extremum.

A useful immediate restriction follows. Any global maximizer covered by Theorem A must satisfy

$$
\boxed{q(t-1)\le m-1,\qquad q\le\left\lfloor\frac{m-1}{t-1}\right\rfloor.}
$$

Thus support sizes beyond this explicit bound can be discarded before evaluating the finite search. The threshold depends only on $(m,t,q)$; the reward $\psi$ and the recovery level enter only through the positive scalar factor $J$.

## 6. Exact finite-support formulas and immediate applications

Define the exponential generating functions

$$
A_t(z)=\sum_{a=0}^{t-1}\frac{z^a}{a!},\qquad
B_t(z)=e^z-A_t(z).
$$

For $C_q\sim\mathrm{Multinomial}(m;1/q,\ldots,1/q)$ and $0\le\ell\le q$,

$$
\Pr(R(C_q)=\ell)
=\frac{m!}{q^m}[z^m]\binom q\ell B_t(z)^\ell A_t(z)^{q-\ell}.
$$

Thus the **general monotone-utility optimization** is the exact discrete search

$$
\boxed{
\max_{p\in\Delta_n}F_\psi(p)
=\max_{k_0\le q\le n}\frac{m!}{q^m}[z^m]
\sum_{\ell=0}^q\psi(\ell)\binom q\ell B_t(z)^\ell A_t(z)^{q-\ell}.}
$$

### 6.1 Paper I: exact fixed-read MDS

Set $`\psi(r)=\mathbf1_{\{r\ge k\}}`$, with $2\le k\le n$, $m\ge kt$. Write

$$
V_q(m,t,k)=\frac{m!}{q^m}[z^m]
\sum_{\ell=k}^q\binom q\ell B_t(z)^\ell A_t(z)^{q-\ell}.
$$

Then

$$
\boxed{\max_{p\in\Delta_n}\Pr_p(R(C)\ge k)=\max_{k\le q\le n}V_q(m,t,k),}
$$

and *every* optimizer is active-uniform. This is an **exact fixed-read theorem**, not a de-Poissonization bound. It complements but does **not** reprove or replace Paper I's independent-Poisson/Gamma analytic optimizer theorem and continuous-budget staircase.

### 6.2 Paper II: exact fixed-read expected terminal cloud

Set $\psi(r)=r$, and put $U_{m,t}=n-R(C)$, the number of unrecovered types. For $m\ge2t$,

```math
\boxed{
\min_{p\in\Delta_n}\mathbb E_p U_{m,t}
=n-\max_{2\le q\le n}q\Pr\!\left(\mathrm{Binomial}(m,1/q)\ge t\right).}
```

Every minimizer is active-uniform, and the maximizing support sizes on the right give the full equality class. Small-read cases, $t\ge2$:

| Read budget | Exact minimizing allocations for expected terminal cloud |
|---|---|
| $m<t$ | Every allocation ties: no recovery is possible. |
| $t\le m\le2t-2$ | Exactly the point masses (support $q=1$). |
| $m=2t-1$ | **Any** allocation with support $q=1$ or $q=2$, including nonuniform two-point weights. |
| $m\ge2t$ | Exactly the optimal active-uniform distributions, with support $q\ge2$. |

This fills the fixed-read optimizer gap in [Paper II, *Nonuniform Coverage and the Terminal-Cloud Staircase*](https://github.com/long-mathematics/mds-coverage-optimization/blob/main/terminal_cloud_staircase.tex). The paper's existing de-Poissonization estimates remain valid and useful, but they no longer represent the sharpest available fixed-read allocation result. **The fixed-read staircase is not yet established** by this theorem.

### 6.3 All higher factorial moments of the recovered count

Take $\psi(r)=\binom rd$, $d\ge2$, $m\ge dt$. Its increments are $\binom{r}{d-1}\ge0$, and $k_0=d$. Since $\binom{R}d$ counts $d$-subsets of recovered cells,

$$
\boxed{
\max_{p\in\Delta_n}\mathbb E_p\binom{R(C)}d
=\max_{d\le q\le n}\binom qd\frac{m!}{q^m}[z^m]
B_t(z)^d e^{(q-d)z}.}
$$

Every optimizer is active-uniform. This is immediately relevant to occupancy and coupon-collector factorial-moment calculations. It is a *finite-sample extremizer theorem*; it does not automatically identify the extremizer of a signed risk or of a joint process with dependent observations.

### 6.4 Nonlinear rewards, randomized decoding thresholds, and generating functions

For any nondecreasing utility that rewards a feasible second-or-higher recovered strand, including $R$, $R^2$, $\sqrt R$, $\min(R,2)$, and nonnegative mixtures of MDS tail indicators, every optimizer is active-uniform. A random decoding threshold $K$, independent of the sampling, with $\psi(r)=\Pr(K\le r)$ is covered whenever it assigns a feasible positive increment at some $k\ge2$.

For $z\ge1$, the utility

$$
\psi_z(r)=z^r-1-(z-1)r
=\sum_{d=2}^r\binom rd(z-1)^d
$$

is monotone with first positive increment at $2$ if $z>1$. It therefore also has active-uniform global optimizers when $m\ge2t$. The best support $q$ can depend on $z$.

### 6.5 A stochastic lower envelope for collection time (**proved**)

Fix $2\le k\le n$ and $t\ge2$, and let $T_p$ be the first read count at which at least $k$ cells have each accumulated at least $t$ reads under i.i.d. sampling from $p$. Then

$$
\Pr_p(T_p\le m)=\Pr_p(R_t(C^{(m)})\ge k).
$$

Define the fixed-read optimum

$$
M_m=\max_{k\le q\le n}V_q(m,t,k),
$$

with $M_m=0$ automatically when $m<kt$. Each $V_q(m,t,k)$ is nondecreasing in $m$, so $M_m$ is nondecreasing and $M_m\to1$. Hence $M_m$ is the distribution function of an integer-valued synthetic stopping time $T_\star$:

$$
\Pr(T_\star\le m)=M_m.
$$

Theorem A gives, simultaneously for every sampling law $p$ and every $m$,

$$
\Pr_p(T_p\le m)\le M_m=\Pr(T_\star\le m),
$$

or equivalently

$$
\boxed{T_p\ge_{\mathrm{st}}T_\star.}
$$

Therefore for every increasing function $\phi$ for which the expectations exist,

$$
\boxed{\mathbb E_p[\phi(T_p)]\ge\mathbb E[\phi(T_\star)].}
$$

This includes all positive moments, increasing convex penalties, and lower bounds on every quantile. In particular,

```math
\boxed{
\mathbb E_pT_p
\ge
\sum_{m\ge0}(1-M_m)
=
\sum_{m\ge0}\left(1-\max_{k\le q\le n}V_q(m,t,k)\right).
}
```

The envelope need not be attained by one fixed distribution $p$: different read budgets can have different optimal supports. Thus $T_\star$ is a universal stochastic benchmark, not necessarily the collection time of a single sampling law.

## 7. Fixed-read support phases: proved endpoints and open middle

The active-uniformity theorem reduces the $n$-dimensional allocation problem to the $n-k+1$ discrete values $V_q(m,t,k)$, but **it does not order these support values as $m$ changes**.

### 7.1 First feasible budget $m=kt$ (**proved**)

Exactly $k$ cells must each receive $t$ reads, so

$$
\boxed{V_q(kt,t,k)=\frac{(kt)!}{(t!)^k}\frac{\binom qk}{q^{kt}}\qquad(q\ge k).}
$$

Thus initial optimal support maximizes $c(q)=\binom qk/q^{kt}$. For real $q>k-1$,

$$
\frac{d}{dq}\log c(q)=\frac1q\left(\sum_{j=0}^{k-1}\frac q{q-j}-kt\right).
$$

The bracket is strictly decreasing for $k\ge2$, so $c(q)$ is unimodal as a function of real $q$ and any two discrete maximizers would have to be adjacent. In fact an adjacent tie is impossible. Equality $c(q)=c(q+1)$ would imply

```math
\frac{\binom{q+1}{k}}{(q+1)^{kt}}
=
\frac{\binom qk}{q^{kt}},
```

hence

$$
q^{kt}=(q+1-k)(q+1)^{kt-1}.
$$

Because $\gcd(q,q+1)=1$ and $kt-1\ge1$, the right side is divisible by $q+1$ whereas the left side is not. Therefore

$$
\boxed{\text{the optimal support at the first feasible budget }m=kt\text{ is unique}.}
$$

This same coefficient $c(q)$ controls the vanishing-budget asymptotic of the *Poissonized* MDS support values, providing a precise bridge between the two models at their small-budget endpoints.

### 7.2 Exact one-read increment formula (**proved**)

Write

$$
D_q(m)=V_q(m+1,t,k)-V_q(m,t,k).
$$

Success can occur for the first time on read $m+1$ exactly when, after $m$ reads, there are $k-1$ recovered cells and the newly sampled cell currently has count $t-1$. By symmetry under the uniform $q$-support law,

```math
\boxed{
D_q(m)
=
\frac{m!}{q^m}[z^m]
\frac{z^{t-1}}{(t-1)!}
\binom{q-1}{k-1}
B_t(z)^{k-1}A_t(z)^{q-k}.
}
```

Equivalently,

```math
\boxed{
D_q(m)
=
\frac{m!}{q^m(t-1)!}
\binom{q-1}{k-1}
[z^{m-t+1}]B_t(z)^{k-1}A_t(z)^{q-k}.
}
```

Hence for $q<r$,

$$
\Delta_{q,r}(m+1)-\Delta_{q,r}(m)=D_r(m)-D_q(m),
$$

where $\Delta_{q,r}(m)=V_r(m,t,k)-V_q(m,t,k)$. This reframes the staircase problem as a comparison of **pivotal increment sequences**. A single-crossing, monotone-ratio, total-positivity, or variation-diminishing theorem for $D_r-D_q$ would feed directly into pairwise crossing uniqueness for the support values.

### 7.3 An explicit finite-read full-support criterion (**proved**)

The eventual-full-support theorem below is asymptotic. A simple union bound gives a finite sufficient condition. For every $q<n$,

$$
1-V_q(m,t,k)\ge\left(\frac{k-1}{q}\right)^m
\ge
\left(\frac{k-1}{n-1}\right)^m,
$$

because forcing every read into one fixed set of $k-1$ cells guarantees failure.

For full support $n$, let $d=n-k+1$. Failure implies that some $d$-set of cells all have counts below $t$. For one fixed such set,

```math
\Pr(C_j\lt t\text{ for all cells in the set})
=
\frac{m!}{n^m}[z^m]e^{(k-1)z}A_t(z)^d.
```

Since the coefficients are nonnegative and $m!/(m-r)!\le m^r$,

$$
\frac{m!}{n^m}[z^m]e^{(k-1)z}A_t(z)^d
\le
\left(\frac{k-1}{n}\right)^m
A_t\left(\frac{m}{k-1}\right)^d.
$$

A union bound over the $\binom n{k-1}$ possible complements therefore gives

$$
1-V_n(m,t,k)
\le
\binom n{k-1}
\left(\frac{k-1}{n}\right)^m
A_t\left(\frac{m}{k-1}\right)^{n-k+1}.
$$

Consequently the explicit condition

$$
\boxed{
\binom n{k-1}
A_t\left(\frac{m}{k-1}\right)^{n-k+1}
\left(\frac{n-1}{n}\right)^m<1
}
$$

guarantees

```math
\boxed{V_n(m,t,k)>V_q(m,t,k)\quad\text{for every }q\lt n.}
```

Thus one can certify unique full-support optimality at a concrete finite read budget without evaluating all support values.

### 7.4 Eventual full support (**proved**)

Fix $q\ge k\ge2$ and $t\ge2$, and put $d=(q-k+1)(t-1)$. Coefficient extraction from the failure event $R<k$ yields

```math
1-V_q(m,t,k)
\sim
\frac{\binom q{k-1}}{((t-1)!)^{q-k+1}(k-1)^d}
\,m^d\left(\frac{k-1}{q}\right)^m
\quad(m\to\infty).
```

For fixed finite $n$, the exponential base $(k-1)/q$ is strictly smaller for larger supports. Therefore **full support $q=n$ is eventually uniquely optimal** for sufficiently large integer $m$.

### 7.5 Remaining discrete staircase questions (**open / conjectural**)

For $q<r$, study $\Delta_{q,r}(m)=V_r(m,t,k)-V_q(m,t,k)$ as an integer sequence in $m$ (or a suitable interpolation). Main goals:

1. **Crossing uniqueness:** Do support comparisons change sign at most once, with an ordering determined by the first-feasible coefficients $c(q)$ and eventual large-$`m`$ behavior?
2. **Adjacent global transitions:** Do globally optimal supports progress only through consecutive integers, with no skipped support?
3. **No re-entry:** Once support $q$ stops being globally optimal, can it ever return?
4. **Strictness and ties:** Are global ties only between adjacent supports, with unique crossing budgets and no triple ties? There may be necessary lattice qualifications because $m$ is integer.
5. **Increment ordering:** Can one prove that $D_r(m)-D_q(m)$ changes sign at most once for $q<r$, or that a suitable ratio of pivotal increment sequences is monotone in $m$? This is now the most concrete route to pairwise crossing uniqueness.
6. **General utilities:** Which parts of the phase structure survive for $F_\psi$ with arbitrary nondecreasing $\psi$? The optimizer classification alone does not imply a universal staircase, and mixtures may change crossing behavior.

The analogous **continuous-budget Poissonized Gamma support staircase has been proved in Paper I**, by different analytic methods (Gamma hazard and quantile geometry). It cannot be carried over to fixed integer $m$ without a new comparison theorem.

**Computational certification agenda.** Exact-rational experiments are useful here only if the scripts and outputs are reproducible. For each tested $(t,k,n)$, a certification script should record: the sign of every adjacent difference $V_{q+1}-V_q$; all pairwise crossing counts; the sequence of globally optimal supports; all exact ties and triple ties; and, most importantly, the sign or ratio pattern of $D_{q+1}$ versus $D_q$. The last diagnostic is intended to expose the variation-diminishing statement needed for proof, not merely accumulate numerical evidence. No unreproduced numerical range should be promoted to an established result in this handoff.

## 8. The transferable abstraction: pivotal exponential-tilt rigidity

For $t\ge2$, this is arguably the main conceptual contribution. The $t=1$ case is the one-sided degeneration in which the swap identity itself already orders derivatives. At higher threshold, **symmetry alone does not justify averaging two coordinates.** A symmetric multilinear or multinomial objective can have nonconcave pair sections and even asymmetric pairwise local maxima. The higher-threshold proof uses *global stationarity equations for all coordinates simultaneously*.

### 8.1 Homogeneity and the tilted-variance Hessian

The fixed-total row-sum identity has an equivalent algebraic interpretation. Any multinomial objective

$$
F(p)=\mathbb E_p[f(Y)],\qquad Y\sim\mathrm{Multinomial}(m;p),
$$

is a homogeneous polynomial of degree $m$. Euler's identity gives

```math
\boxed{\nabla^2F(p)\,p=(m-1)\nabla F(p).}
```

At an interior stationary point on the simplex, $\nabla F=\lambda\mathbf1$, and Euler's first identity gives $\lambda=mF$. Thus the common-row-sum cancellation can be viewed either as deterministic conservation of the multinomial total or as homogeneity of the objective. The former is the probabilistic realization; the latter is the more portable algebraic abstraction.

There is also an exact variance form. Assume $f\ge0$ and $F(p)>0$, and tilt the multinomial law by $f$:

$$
Q_f(y)=\frac{\Pr_p(Y=y)f(y)}{F(p)}.
$$

At an interior stationary point,

$$
\mathbb E_{Q_f}[Y_i]=mp_i.
$$

For every tangent vector $v$ with $\sum_i v_i=0$, put

$$
S_v(Y)=\sum_i\frac{v_iY_i}{p_i}.
$$

A direct score calculation yields

```math
\boxed{
\frac{D_v^2F}{F}
=
\mathrm{Var}_{Q_f}(S_v)
-
 m\sum_i\frac{v_i^2}{p_i}.
}
```

The second term is exactly the variance of $S_v$ under the original multinomial law. Hence tangent curvature is a **tilted-versus-untilted variance comparison**.

For the minimum-block direction used in (4.8), with $`I=\{i:p_i=x\}`$, $|I|=r$, and $Y_I=\sum_{i\in I}Y_i$,

$$
S_v(Y)=\frac{Y_I}{rx}-m.
$$

Thus a positive-curvature contradiction is equivalently an overdispersion statement for the total count in the smallest-probability block under the $f$-tilted law. When $f$ is a success indicator, $Q_f$ is simply the success-conditioned multinomial law.

### Ingredient A — a nonnegative pivotal boundary

Differentiating a success or reward functional adds one observation to one cell. The common baseline contribution cancels along tangent directions, leaving a *nonnegative pivotal mass* $J_i$. Positivity permits normalization into a genuine probability $Q_i$; this is essential for applying convexity to a log moment-generating function. For signed or nonmonotone objectives, this step may fail.

### Ingredient B — an involution with exponential likelihood ratio

A coordinate swap $\tau_{ij}$ exchanges pivotal events and changes mass by $e^{sZ}$, with $s=\log(p_i/p_j)$ and $Z=X_j-(t-1)$. The utility increment depends only on total recovery count and is unchanged by swapping cell labels. At a stationary point $J_i=J_j$, the tilt has normalization one:

$$
\mathbb E_{Q_i}[e^{sZ}]=1.
$$

### Ingredient C — strict convexity forces two opposite conditional signs

**Abstract swap-tilt sign lemma.** If $Z$ is a nonconstant real random variable, $s\ne0$, and $\mathbb E[e^{sZ}]=1$, then for $\Phi(u)=\log\mathbb E[e^{uZ}]$,

$$
\Phi(0)=\Phi(s)=0,\qquad
\begin{cases}
\Phi'(s)<0<\Phi'(0),&s<0,\\
\Phi'(0)<0<\Phi'(s),&s>0.
\end{cases}
$$

Thus the original and exponentially tilted distributions have conditional means on opposite sides of the pivotal threshold. It is an **equality-of-normalizers + strict-convexity** principle, not a generic property of symmetric objectives.

### Ingredient D — conservation / homogeneity synchronizes the rows

Under all $Q_i$, the multinomial count vector has the same deterministic total $\sum_jX_j=m-1$, and $X_i=t-1$. Therefore the conditional deviations $\alpha_{ij}$ have a common row sum independent of $i$. At the Hessian level this is exactly the cancellation predicted by Euler homogeneity, $`\nabla^2F\,p=(m-1)\nabla F`$. The fixed-total identity is therefore the clean probabilistic realization of a more general homogeneous-polynomial constraint. Independent Poisson counts do **not** lie in one homogeneous degree, so this exact Euler synchronization is absent after mixing over total count.

### Ingredient E — a structured minimum-block second variation

Pairwise smoothing by itself may not improve $F_\psi$. Instead, at a hypothetical nonuniform local maximum: (i) use within-minimum-block directions to establish $\alpha_0\ge0$, (ii) raise the whole minimum block and lower all other probabilities proportionally, and (iii) combine strict cross-block signs with row-sum cancellation to get $D_v^2F_\psi>0$. This forces a saddle direction at every nonuniform stationary point.

**Reusable template:**

$$
\boxed{
\text{positive pivotal measure}
\ \longrightarrow\ \text{swap-induced exponential tilt}
\ \longrightarrow\ \text{conditional-mean ordering}
\ \longrightarrow\ \text{conserved row sums}
\ \longrightarrow\ \text{positive-curvature contradiction}.
}
$$

**Checklist when transferring it:** Identify a *positive* pivot; identify a label-swapping involution preserving the pivot reward; compute its *exact* likelihood ratio; derive equal normalizers from first-order stationarity; verify nonconstant tilt statistic; exploit the homogeneous/Euler constraint or an equivalent conserved statistic; derive the exact tangent Hessian; and construct a minimum-block perturbation. Losing even one ingredient may invalidate the rigidity conclusion.

### 8.2 Single-pivotal-layer abstraction and a sharpness boundary

The proof uses the common-threshold utility structure through a more primitive property: adding one observation to coordinate $i$ changes the reward on a **single coordinate count layer**. Abstractly, the relevant pattern is

```math
f(x+e_i)-f(x)=\mathbf1_{\{x_i=a\}}w_i(x),
```

where $w_i(x)\ge0$ and the weights are equivariant under relabeling. The present theorem has $a=t-1$ and $w_i(x)=d_{R(x)+1}$. A fully abstract rigidity theorem would additionally need the positivity, swap-normalizer, nonconstancy, and endpoint-feasibility hypotheses used in Section 4; the display above by itself is **not** asserted to be sufficient.

The single pivotal layer is substantive. If two threshold layers contribute simultaneously, active-uniformity can fail. For example, take $n=8$, $m=14$, and

```math
G(p)
=0.3\,\mathbb E\#\{i:C_i\ge1\}
+\mathbb E\#\{i:C_i\ge5\}.
```

For the two-level allocation

$$
p=\left(\frac{79}{200},\frac{79}{200},\frac7{200},\frac7{200},\frac7{200},\frac7{200},\frac7{200},\frac7{200}\right),
$$

direct finite binomial-tail evaluation gives

$$
G(p)\approx2.722210.
$$

Among all active-uniform allocations on $q=1,\ldots,8$ cells, the best value occurs at $q=3$ and is

$$
G(u_3)\approx2.470416.
$$

Hence no active-uniform allocation is globally optimal for this two-threshold objective. The common single threshold is therefore not merely a convenient proof artifact.

### 8.3 Relation to Lorentzian/Hodge-type concavity

The success polynomials are not generally covered by Lorentzian-polynomial concavity. Brändén and Huh showed that a nonzero Lorentzian homogeneous polynomial has a Hessian with exactly one positive eigenvalue at every point of the positive orthant. In contrast, Section 5.1 produces active-uniform points at which the tangent Hessian is positive definite; the radial direction is also positive by homogeneity, while the radial--tangent cross terms vanish at a simplex stationary point. Such an objective therefore has multiple positive Hessian directions and cannot be Lorentzian. This is useful negative information: the pivotal-tilt proof is not a disguised application of Lorentzian/Hodge concavity. See P. Brändén and J. Huh, *Lorentzian polynomials*, Annals of Mathematics 192 (2020), 821--891; arXiv:1902.03719.

## 9. Connections with other research (distinguish identities from theorems)

| Program | Reliable transfer | Principal obstruction / status |
|---|---|---|
| **Paper I: fixed-read MDS** | Full optimizer classification and exact finite reduction. | Discrete support staircase not proved. |
| **Paper II: expected terminal cloud** | Exact fixed-read optimizer and all equality exceptions. | Existing Poissonized support staircase is distinct; no fixed-read staircase yet. |
| **Coupon collectors and occupancy factorial moments** | For $t=1$, Wong--Yue gives classical Schur-concavity of distinct-count tails; the present swap proof supplies a sharp strict-derivative formulation. For $t\ge2$, the new theorem gives exact finite-sample extremizers of $\mathbb E\binom Rd$, $d\ge2$, and the fixed-read maxima assemble into the stochastic lower envelope $T_\star$ for collection time. | The envelope need not be attained by one sampling law because the optimizing support may depend on $m$. Joint path laws and signed risks require separate arguments. |
| **Random read counts / dropout** | Mixing fixed-read objectives over an allocation-independent read-count law preserves symmetry and the common threshold. This is a natural extension containing deterministic read count and Poissonization as special cases. | The mixture is no longer homogeneous of one degree; the Euler/row-sum cancellation breaks. Active-uniformity is **conjectural**, not proved. |
| **Balanced Turán inducibility** | At the first feasible budget $m=kt$, the polynomial $\binom qk/q^{kt}$ is the same analytic shape that appears in balanced complete-multipartite inducibility. | The relevant Bollobás--Egawa--Harris--Jin conjecture was resolved by [Liu--Ma--Zhu (2026)](https://arxiv.org/abs/2601.10548); do not claim a new inducibility theorem from this specialization. |
| **Lorentzian-polynomial methods** | Homogeneity and Hessian signatures make the comparison natural. | Some success polynomials have several positive Hessian directions, so they are not Lorentzian; Hodge/Lorentzian concavity does not subsume the present argument. |
| **Good–Turing seen-$`t`$-times counts** | Any nondecreasing *utility of the number of $`t`$-frequent symbols* is covered. | Good–Turing fixed-count MSE is a different, generally nonmonotone statistic: the positive pivot may fail. Do not claim the MSE conjecture is solved. |
| **Shotgun sequencing, epidemic/extinction models** | Applies to *genuinely multinomial*, exchangeable one-step count allocations with common threshold. | Overlapping reads, dependencies, different thresholds, branching, and geometric correlations break hypotheses. |
| **Poisson–binomial comparison / sharpened Kontorovich / 8/9 program** | The exact Bernoulli swap likelihood ratio exists (see below). | No fixed total count, and total variation can involve signed terms; no general extremizer theorem follows yet. |
| **Luce/Tsetlin, CLIMB, LRU, random-permutation programs** | The exponential-race swap likelihood ratio exists (see below). | No automatic pivotal stationarity or conserved row sum; many stationary-law observables yield vacuous swap equalities. |
| **Poissonized MDS/Gamma** | One can form analogous Poisson pivotal tilts for integer threshold counts. | The fixed-total row-sum cancellation is absent; the proved Gamma hazard/tail-ratio method is not superseded. |

Two exact identities that might help in future, **without constituting transferred optimizer theorems**:

**Independent Bernoulli coordinates.** Write $\theta_i=\log(p_i/(1-p_i))$, and swap $x_i,x_j$. Then

$$
\frac{\Pr_p(X=\tau_{ij}x)}{\Pr_p(X=x)}
=\exp\big((\theta_i-\theta_j)(x_j-x_i)\big).
$$

A positive pivotal boundary and stationary-normalizer equality could produce sign information, but there is no multinomial fixed-total row-sum identity.

**Independent exponential-race clocks.** For $T_i\sim\mathrm{Exp}(p_i)$ independent,

$$
\frac{f_p(\tau_{ij}t)}{f_p(t)}
=\exp\big((p_i-p_j)(t_i-t_j)\big).
$$

This resembles marked-clock switching in Luce/Tsetlin analyses, but clock differences are not fixed-sum counts. The useful transfer would require finding an appropriate nontrivial pivotal event and a replacement curvature/conservation principle.

## 10. Most useful follow-up research directions

**A. Finish the proof audit and prior-art check (immediate).** Independently verify every quantified boundary and strictness claim in the $t\ge2$ theorem (especially the endpoint-face argument), the exact quadratic-stability formula, the one-read increment identity, the stochastic-envelope deduction, and the explicit finite full-support criterion. For $t=1$, treat Wong--Yue's Schur-concavity theorem as established prior art; novelty, if any, lies only in the unifying swap presentation and sharpened strict/equality formulation. Do not treat a compact proof as proof of novelty.

**B. Paper integration (immediate, after audit).** In [Paper I](https://github.com/long-mathematics/mds-coverage-optimization/blob/main/gamma_mds_active_uniform.tex), add Theorem A, its full pivotal-tilt proof, the exact barycenter stability test, the fixed-read MDS corollary, the unique first-feasible support, the increment formula, the finite full-support criterion, and the stochastic collection-time envelope. Preserve the independent-Poisson/Gamma theorems and phase results. In [Paper II](https://github.com/long-mathematics/mds-coverage-optimization/blob/main/terminal_cloud_staircase.tex), add the $\psi(r)=r$ fixed-read expected-cloud theorem with all small-read exceptions and update abstract, cross-references, theorem registry, README, and status metadata. Use focused PRs and keep proved, computational, and conjectural statements visibly separated.

**C. Exact fixed-read support staircase (highest-value new mathematics).** Use the pivotal increment sequence

$$
D_q(m)=V_q(m+1,t,k)-V_q(m,t,k)
$$

as the primary object. Seek a monotone ratio, total-positivity, variation-diminishing, log-concavity, or likelihood-ratio theorem that forces $D_r-D_q$ to change sign at most once for $q<r$. The continuous Gamma staircase can suggest the correct direction but is not a proof. Exact-rational computation should be organized around certifying increment sign patterns, pairwise crossings, adjacent transitions, and ties.

**D. Classify the zero-Hessian boundary.** When $m-1=q(t-1)$, every tangent quadratic term vanishes. Determine the first nonzero homogeneous term in the expansion at $u_q$, first for MDS tails and then for general monotone rewards. The example $m=4,t=2,q=3$ is a cubic saddle, so no universal ``quartic minimum'' rule is available. A complete higher-order classification would finish the local geometry of every active-uniform candidate.

**E. General rigidity for homogeneous single-pivot families.** Abstract the proof under hypotheses of a nonnegative single-layer increment, swap-equivariance, exponential likelihood ratio, stationary normalizer equality, nonconstant tilt statistic, and an Euler/homogeneity Hessian constraint. Determine which endpoint-feasibility assumptions are really necessary and construct counterexamples when a hypothesis is removed.

**F. Random read-count active-uniformity (open conjecture).** Let $N$ be an allocation-independent nonnegative integer random variable and optimize

```math
\mathbb E\big[\psi(R_t(C^{(N)}))\big]
=
\sum_m\Pr(N=m)F_{\psi,m}(p).
```

Conjecture, cautiously, that under the same monotonicity/common-threshold hypotheses every global optimizer is still active-uniform. This contains deterministic fixed read count and Poissonized integer-shape sampling as special cases. The present proof does not establish it because mixing degrees destroys the exact Euler/row-sum cancellation. Search first for counterexamples before investing in a proof.

**G. Boundaries and controlled extensions.** The explicit two-threshold example in Section 8.2 shows that multiple pivotal count layers can force genuinely two-level optimizers. Explore heterogeneous thresholds $t_i$, nonidentical rewards, dependent occupancy processes, and monotone functions of the full recovery vector only with sharply stated extra hypotheses. For nonmonotone utilities, pivotal weights can change sign and the present proof fails at its first step.

**H. Connections to other programs.** Test conditional-tilt signs in Poisson--binomial comparison and exponential-clock switching in Luce/CLIMB. Prioritize exact identities, conditional lemmas, and counterexamples. For inducibility, treat the balanced Turán specialization as prior-art connection rather than a new result; for Lorentzian methods, Section 8.3 records an explicit structural obstruction.

## 11. Suggested immediate prompts for a fresh AI context

1. **Adversarial proof check:** “Independently referee Theorem A and the full proof in Sections 3--5. Check score differentiation, stationary-normalizer equality, feasibility of both strict-convexity configurations, the endpoint $q=k_0$, the minimum-block Hessian identity, all equality cases, and whether any monotone-utility counterexample exists.”
2. **Quadratic and higher-order local geometry:** “Verify the exact barycenter Hessian formula. Then classify the degenerate boundary $m-1=q(t-1)$ by computing the first nonzero higher-order term; begin with MDS threshold rewards.”
3. **Discrete phases via pivotal increments:** “Use the exact formula for $D_q(m)=V_q(m+1)-V_q(m)$ to prove or refute pairwise single crossings. Search for monotone ratios, total positivity, variation diminution, or coefficient-ratio inequalities before attacking $V_r-V_q$ directly.”
4. **Exact computational certification:** “Build a rational-arithmetic staircase test suite that records every adjacent and pairwise crossing, optimal-support sequence, exact tie, and $D_{q+1}/D_q$ sign pattern. Produce scripts and machine-readable output before citing any numerical range.”
5. **General transfer lemma:** “Abstract the proof into a rigidity theorem for homogeneous swap-equivariant multinomial objectives with a nonnegative single pivotal layer. Identify necessary endpoint and nonconstancy assumptions, and give counterexamples when each is removed.”
6. **Random-read conjecture:** “For an allocation-independent random read count $N$, determine whether mixtures $\sum_m\Pr(N=m)F_m(p)$ still have only active-uniform global optimizers. Search systematically for counterexamples before attempting to replace the lost Euler cancellation.”
7. **Paper implementation:** “Integrate the audited fixed-read theorem, barycenter stability, first-budget uniqueness, increment identity, finite full-support criterion, and stochastic collection-time envelope into Papers I and II through small independently auditable PRs; preserve the distinction between fixed-read and Poissonized results.”
8. **Novelty check:** “Survey classical and recent occupancy, coupon collector, multinomial threshold coverage, DNA storage, MDS, Schur-convexity, and inducibility literature for equivalents or special cases of the higher-threshold monotone-utility theorem. Treat Wong--Yue and Liu--Ma--Zhu as prior art where applicable.”

## 12. Notes to avoid misleading a new context

- **Do not conflate** exact fixed $m$ with independent Poisson/Gamma intensity allocation: active-uniformity is now proved for the former under Theorem A, but its **support phase ordering** is still open; the latter has its own analytical results in Paper I and II.
- **Do not claim the $t=1$ Schur-concavity theorem as new.** The distinct-outcomes tail theorem is classical (Wong--Yue, 1973). The useful addition here is the unified pivotal-swap proof, strict derivative ordering, equality information, and the contrast with the genuinely higher-threshold $t\ge2$ rigidity mechanism.
- **Do not weaken** the $k_0$ feasibility hypothesis when claiming every global maximizer is active-uniform. The $k=1$ pigeonhole ties supply counterexamples.
- **Do not say** every face barycenter is a local maximum; the exact Hessian sign is controlled by $m-1-q(t-1)$, and the equality case requires higher-order analysis.
- **Do not classify the zero-Hessian boundary from second order.** In particular, $m=4,t=2,q=3$ gives a degenerate saddle with a sign-changing cubic term.
- **Do not claim** individual pair sections are maximized by equalizing the pair; the proof does not depend on pairwise symmetrization.
- **Do not say** monotonicity is logically necessary for truth in every model; it is the clean sufficient condition supporting the positive pivotal tilt. Nonmonotone cases require new work.
- **Do not generalize from one threshold to several threshold layers.** Section 8.2 gives an explicit two-threshold objective whose global optimizer cannot be active-uniform.
- **Do not treat the stochastic envelope $T_\star$ as automatically attainable by one sampling law.** It is assembled pointwise from the best fixed-read support and may switch support with $m$.
- **Do not report random-read active-uniformity as proved.** Mixing read counts destroys single-degree homogeneity; this remains a conjectural extension.
- **Do not promote** informal computational counts from previous dialogue unless exact scripts or data can be produced and rerun.
- **Do not infer** novelty, manuscript publication, GitHub commits, or completed PRs from the proof alone.

**Bottom line:** At $t=1$, the classical Wong--Yue Schur-concavity theorem admits a short one-sided pivotal-swap proof with strict derivative ordering and unique full uniformity whenever a genuinely attainable higher distinct-count level is rewarded. For $t\ge2$, the rigorous advance is the generalized exact fixed-read active-uniformity theorem with its sharp pigeonhole exception class, together with exact quadratic stability of every active-uniform point, a unique first-feasible support, a pivotal one-read increment formula, an explicit finite full-support criterion, and a universal stochastic lower envelope for collection time. Conceptually, the method is **single-layer pivotal exponential-tilt rigidity plus homogeneity/Euler-driven Hessian cancellation**, equivalently a tilted-variance overdispersion argument. The leading open target is the **exact integer-read support staircase**, with the increment sequence $D_q(m)$ now the most concrete route; secondary targets are the zero-Hessian higher-order classification, an abstract single-pivot rigidity theorem, and the random-read-count extension.
