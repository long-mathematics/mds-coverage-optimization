# Pivotal exponential-tilt rigidity and fixed-read active-uniformity

**Research handoff — October 11, 2026**  
**Research context:** Christopher D. Long; [MDS Coverage Optimization](https://github.com/long-mathematics/mds-coverage-optimization).  
**Purpose:** Supply a fresh AI research context with the mathematical statements, a self-contained proof, the underlying transferable mechanism, its applications to Papers I and II, exact boundary cases, remaining conjectures, and a prioritized follow-up agenda.

> **Status discipline.** The theorem and calculations below have been checked by direct mathematical argument within the conversation, but have **not** been independently peer-reviewed or formally verified in Lean. A systematic prior-art search has **not** been completed. Statements labeled **proved** follow from the supplied proof; statements labeled **open**, **conjectural**, or **possible transfer** must not be reported as proved. The manuscripts have **not** been edited or merged as part of this handoff. Do not import an earlier unsupported claim of “776 computational checks” as an established experiment.

## 1. One-paragraph executive summary

For fixed-read occupancy counts $C\sim\mathrm{Multinomial}(m;p)$, let $`R(C)=\#\{i:C_i\ge t\}`$ count cells recovered at common threshold $t\ge2$. A short stationarity-plus-curvature argument establishes that **every optimizer of $\mathbb E[\psi(R)]$ is uniform on its positive support**, for any nondecreasing utility $\psi$, as soon as some *feasible, positively rewarded* recovery level $k\ge2$ exists. It generalizes exact multinomial MDS success ($`\psi(r)=\mathbf1_{\{r\ge k\}}`$), gives the exact fixed-read terminal-cloud optimizer for Paper II ($\psi(r)=r$), and controls higher factorial moments of recovered-count statistics. The mechanism is a **positive pivotal measure, a coordinate-swap likelihood ratio that is an exponential tilt, strict convexity of a conditional log moment-generating function, a conserved total-count row-sum identity, and a minimum-coordinate-block Hessian contradiction**. This does *not* by itself prove the exact discrete fixed-read support staircase (single crossings, adjacent transitions, no re-entry), which is the main remaining target.

## 2. Definitions, scope, and theorem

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

## 3. Complete proof of Theorem A

It suffices to analyze the relative interior of a face with $q\ge k_0$ positive probabilities, relabeled $p_1,\ldots,p_q>0$, $\sum_i p_i=1$. On this face put $a=t-1$ and let $X\sim\mathrm{Multinomial}(m-1;p)$. The hypothesis $m\ge k_0t\ge2t$ ensures $m-1\ge0$.

### 3.1 Positive pivotal derivatives

Differentiating the degree-$`m`$ multinomial polynomial gives

```math
\partial_iF_\psi(p)=m\,\mathbb E[\psi(R(X+e_i))].
```

Adding a read to $i$ affects recovery only at $X_i=a$; the utility change is $d_{R(X)+1}$. Thus

```math
\partial_iF_\psi=m(A+J_i),\qquad
A=\mathbb E[\psi(R(X))],\qquad
J_i=\mathbb E[\mathbf1_{\{X_i=a\}}d_{R(X)+1}].\tag{3.1}
```

At a relative-interior stationary point, the Lagrange multiplier equations imply

$$
J_1=\cdots=J_q=:J.\tag{3.2}
$$

**Strict positivity:** $J_i>0$ on every such face. Choose $X_i=t-1$, choose $k_0-1$ other coordinates with at least $t$ observations, and put all remaining $m-k_0t\ge0$ observations in one of those recovered cells. This gives $R(X)=k_0-1$ and a term of weight $d_{k_0}>0$. Every selected configuration has positive multinomial mass.

At stationarity, define *probability measures*, not merely signed weights,

```math
Q_i(x)=\frac{\Pr_p(X=x)\,\mathbf1_{\{x_i=a\}}\,d_{R(x)+1}}{J},
\qquad
\mu_{ij}=\mathbb E_{Q_i}[X_j],\qquad
\alpha_{ij}=\mu_{ij}-a.\tag{3.3}
```

Then $\alpha_{ii}=0$ and the fixed-total constraint $\sum_jX_j=m-1$ gives identical row sums

$$
\boxed{\sum_{j=1}^q\alpha_{ij}=m-1-qa=:c\quad\text{for every }i.}\tag{3.4}
$$

### 3.2 Exact swap-tilt identity and strict sign rule

For distinct $i,j$ and a configuration $x$ with $x_i=a$, swap its $i,j$ coordinates, producing $\tau_{ij}x$. The pivotal weight $d_{R(x)+1}$ is unchanged, while

$$
\frac{\Pr_p(X=\tau_{ij}x)}{\Pr_p(X=x)}
=\left(\frac{p_i}{p_j}\right)^{x_j-a}.
$$

Since $\tau_{ij}$ exchanges the pivotal sets for $i,j$, at stationarity, with $\rho=p_i/p_j$,

$$
\boxed{\mathbb E_{Q_i}[\rho^{X_j-a}]=1.}\tag{3.5}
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
\boxed{p_i\lt p_j\ \Longrightarrow\ \alpha_{ij}>0,\quad\alpha_{ji}<0\qquad(q>k_0).}\tag{3.6}
```

**Interpretation:** Conditioned on the *smaller* cell being one count short of recovery, a larger cell has conditional count above $t-1$; reversing the pivotal cell reverses the inequality. Equality of the two pivotal normalizers is what makes the two log-MGF zeros coincide.

### 3.3 The exact tangent Hessian

For every tangent direction $v\in\mathbb R^q$ with $\sum_iv_i=0$, (3.1) implies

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
=\boxed{\sum_{i,j}v_iv_j\frac{\alpha_{ij}}{p_j}},\tag{3.7}
$$

because the common $a$ term vanishes when $\sum_iv_i=0$.

### 3.4 Minimum-coordinate-block curvature contradiction

Suppose $q>k_0$ and a nonuniform relative-interior local maximum exists. Let $x=\min_i p_i$, $`I=\{i:p_i=x\}`$, $r=|I|$, and $\sigma=1-rx>0$. For distinct $i,h\in I$, permutation symmetry gives $\alpha_{ih}=\alpha_{hi}=:\alpha_0$.

If $r\ge2$, use $v=e_i-e_h$ in (3.7):

$$
\frac{D_v^2F_\psi}{mJ}=-\frac{2\alpha_0}{x}.
$$

A local maximum therefore requires $\alpha_0\ge0$; if $r=1$ the $\alpha_0$ term below is absent.

Choose a second tangent direction that increases all smallest coordinates equally while proportionally decreasing all others:

$$
v_i=\frac\sigma r\ (i\in I),\qquad v_j=-p_j\ (j\notin I).\tag{3.8}
$$

For $j\notin I$ write $\alpha_{jI}$ for the common value $\alpha_{ji}$, $i\in I$. Since $p_j>x$, (3.6) yields $\alpha_{jI}<0$. Substituting (3.8) into (3.7) and using the row-sum identity (3.4) **exactly cancels the terms involving $c$**:

$$
\boxed{
\frac{D_v^2F_\psi}{mJ}
=\frac1x\left[
\frac{\sigma(r-1)}r\alpha_0
-\sum_{j\notin I}p_j\alpha_{jI}
\right]>0.}\tag{3.9}
$$

This contradicts the second-order necessary condition for a local maximum. Crucially, ordinary pairwise smoothing is **not** required to improve the objective; the specially constructed *collective minimum-block direction* is what works.

### 3.5 Endpoint face $q=k_0$

The strict-convexity argument of Section 3.2 should **not** be invoked here: the pivotal conditional variable need not be nonconstant. Instead, if $X_i=t-1$, then $R(X)\ge1$, since $m\ge k_0t>k_0(t-1)$. Minimality of $k_0$ forces all positively weighted pivotal configurations to have $R(X)=k_0-1$: increments $d_2,\ldots,d_{k_0-1}$ vanish, and $R(X)\le k_0-1$.

Therefore **all other $k_0-1$ cells** must be recovered on the support of $Q_i$. In particular $X_j-a\ge1$ for $j\ne i$. If $p_i<p_j$, (3.5) becomes

$$
1=\mathbb E_{Q_i}[\rho^{X_j-a}]<1,
$$

an impossibility. Thus every stationary point on the $k_0$-face is uniform.

### 3.6 Excluding smaller supports and proving all equality cases

If the support has $q<k_0$, no rewarded second-or-higher recovery level is attainable, so $F_\psi(p)\le\psi(1)$. On any $k_0$-support, $R(C)\ge1$ almost surely (pigeonhole), and $R(C)=k_0$ occurs with positive probability; hence $F_\psi(p)>\psi(1)$ because $d_{k_0}>0$. Thus a global optimizer has support $q\ge k_0$, lies in that face's relative interior, and must be its barycenter. Since every $u_q$ is an admissible candidate, precisely those barycenters attaining the finite maximum, and their permutations, are all global maximizers. **QED.**

## 4. Why the local-maximizer wording needs care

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

## 5. Exact finite-support formulas and immediate applications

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

### 5.1 Paper I: exact fixed-read MDS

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

### 5.2 Paper II: exact fixed-read expected terminal cloud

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

### 5.3 All higher factorial moments of the recovered count

Take $\psi(r)=\binom rd$, $d\ge2$, $m\ge dt$. Its increments are $\binom{r}{d-1}\ge0$, and $k_0=d$. Since $\binom{R}d$ counts $d$-subsets of recovered cells,

$$
\boxed{
\max_{p\in\Delta_n}\mathbb E_p\binom{R(C)}d
=\max_{d\le q\le n}\binom qd\frac{m!}{q^m}[z^m]
B_t(z)^d e^{(q-d)z}.}
$$

Every optimizer is active-uniform. This is immediately relevant to occupancy and coupon-collector factorial-moment calculations. It is a *finite-sample extremizer theorem*; it does not automatically identify the extremizer of a signed risk or of a joint process with dependent observations.

### 5.4 Nonlinear rewards, randomized decoding thresholds, and generating functions

For any nondecreasing utility that rewards a feasible second-or-higher recovered strand, including $R$, $R^2$, $\sqrt R$, $\min(R,2)$, and nonnegative mixtures of MDS tail indicators, every optimizer is active-uniform. A random decoding threshold $K$, independent of the sampling, with $\psi(r)=\Pr(K\le r)$ is covered whenever it assigns a feasible positive increment at some $k\ge2$.

For $z\ge1$, the utility

$$
\psi_z(r)=z^r-1-(z-1)r
=\sum_{d=2}^r\binom rd(z-1)^d
$$

is monotone with first positive increment at $2$ if $z>1$. It therefore also has active-uniform global optimizers when $m\ge2t$. The best support $q$ can depend on $z$.

## 6. Fixed-read support phases: proved endpoints and open middle

The active-uniformity theorem reduces the $n$-dimensional allocation problem to the $n-k+1$ discrete values $V_q(m,t,k)$, but **it does not order these support values as $m$ changes**.

### 6.1 First feasible budget $m=kt$ (**proved**)

Exactly $k$ cells must each receive $t$ reads, so

$$
\boxed{V_q(kt,t,k)=\frac{(kt)!}{(t!)^k}\frac{\binom qk}{q^{kt}}\qquad(q\ge k).}
$$

Thus initial optimal support maximizes $c(q)=\binom qk/q^{kt}$. For real $q>k-1$,

$$
\frac{d}{dq}\log c(q)=\frac1q\left(\sum_{j=0}^{k-1}\frac q{q-j}-kt\right).
$$

The bracket is strictly decreasing for $k\ge2$, so $c(q)$ is unimodal as a function of real $q$ and its discrete maximizers are one support or two adjacent supports. This same coefficient $c(q)$ controls the vanishing-budget asymptotic of the *Poissonized* MDS support values, providing a precise bridge between the two models at their small-budget endpoints.

### 6.2 Eventual full support (**proved**)

Fix $q\ge k\ge2$ and $t\ge2$, and put $d=(q-k+1)(t-1)$. Coefficient extraction from the failure event $R<k$ yields

```math
1-V_q(m,t,k)
\sim
\frac{\binom q{k-1}}{((t-1)!)^{q-k+1}(k-1)^d}
\,m^d\left(\frac{k-1}{q}\right)^m
\quad(m\to\infty).
```

For fixed finite $n$, the exponential base $(k-1)/q$ is strictly smaller for larger supports. Therefore **full support $q=n$ is eventually uniquely optimal** for sufficiently large integer $m$.

### 6.3 Remaining discrete staircase questions (**open / conjectural**)

For $q<r$, study $\Delta_{q,r}(m)=V_r(m,t,k)-V_q(m,t,k)$ as an integer sequence in $m$ (or a suitable interpolation). Main goals:

1. **Crossing uniqueness:** Do support comparisons change sign at most once, with an ordering determined by the first-feasible coefficients $c(q)$ and eventual large-$`m`$ behavior?
2. **Adjacent global transitions:** Do globally optimal supports progress only through consecutive integers, with no skipped support?
3. **No re-entry:** Once support $q$ stops being globally optimal, can it ever return?
4. **Strictness and ties:** Are global ties only between adjacent supports, with unique crossing budgets and no triple ties? There may be necessary lattice qualifications because $m$ is integer.
5. **General utilities:** Which parts of the phase structure survive for $F_\psi$ with arbitrary nondecreasing $\psi$? The optimizer classification alone does not imply a universal staircase, and mixtures may change crossing behavior.

The analogous **continuous-budget Poissonized Gamma support staircase has been proved in Paper I**, by different analytic methods (Gamma hazard and quantile geometry). It cannot be carried over to fixed integer $m$ without a new comparison theorem.

## 7. The transferable abstraction: pivotal exponential-tilt rigidity

This is arguably the main conceptual contribution. **Symmetry alone does not justify averaging two coordinates.** A symmetric multilinear or multinomial objective can have nonconcave pair sections and even asymmetric pairwise local maxima. The proof uses *global stationarity equations for all coordinates simultaneously*.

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

### Ingredient D — a conserved statistic synchronizes the rows

Under all $Q_i$, the multinomial count vector has the same deterministic total $\sum_jX_j=m-1$, and $X_i=t-1$. Therefore the conditional deviations $\alpha_{ij}$ have a common row sum independent of $i$. This is the conservation law that makes the global Hessian contradiction work. Independent Poisson counts do **not** have this deterministic row sum; the corresponding terms need not cancel.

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

**Checklist when transferring it:** Identify a *positive* pivot; identify a label-swapping involution preserving the pivot reward; compute its *exact* likelihood ratio; derive equal normalizers from first-order stationarity; verify nonconstant tilt statistic; find a deterministic conserved statistic; derive the exact tangent Hessian; and construct a minimum-block perturbation. Losing even one ingredient may invalidate the rigidity conclusion.

## 8. Connections with other research (distinguish identities from theorems)

| Program | Reliable transfer | Principal obstruction / status |
|---|---|---|
| **Paper I: fixed-read MDS** | Full optimizer classification and exact finite reduction. | Discrete support staircase not proved. |
| **Paper II: expected terminal cloud** | Exact fixed-read optimizer and all equality exceptions. | Existing Poissonized support staircase is distinct; no fixed-read staircase yet. |
| **Coupon collectors and occupancy factorial moments** | Exact finite-sample extremizers of $\mathbb E\binom Rd$, $d\ge2$. | Does not automatically apply to joint path laws or signed risk. Classical full-collection uniformity is not by itself a new novelty claim. |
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

## 9. Most useful follow-up research directions

**A. Finish the proof audit and prior-art check (immediate).** Independently verify every quantified boundary and strictness claim (especially Section 3.5), check the exact finite-support coefficient, and search occupancy/coupon-collector literature for existing versions of monotone-utility active-uniformity. Do not treat a compact proof as proof of novelty. If desired, build exact rational small-instance tests, clearly distinguished from proof.

**B. Paper integration (immediate, after audit).** In [Paper I](https://github.com/long-mathematics/mds-coverage-optimization/blob/main/gamma_mds_active_uniform.tex), add Theorem A as the unifying fixed-read theorem, its full pivotal-tilt proof, fixed-read MDS corollary, finite-search formula, and *correctly qualified* local rigidity wording. Preserve the existing independent-Poisson/Gamma theorems and phase results. In [Paper II](https://github.com/long-mathematics/mds-coverage-optimization/blob/main/terminal_cloud_staircase.tex), add the $\psi(r)=r$ fixed-read expected-cloud theorem with all small-read exceptions, and update the abstract, cross-references, theorem registry, README, and status metadata. Update existing text that says higher-threshold fixed-read optimization is unresolved. Use focused PRs, build/test/audit checks, and do not silently rewrite old proofs.

**C. Exact fixed-read support staircase (highest-value new mathematics).** Find discrete variation-diminishing, coefficient-ratio, total-positivity, or likelihood-ratio tools for comparing $V_q(m,t,k)$ at successive integer read budgets. The continuous Gamma support staircase can suggest correct statements but is not a proof. Look for integer-lattice ties and possible early-support anomalies rather than presuming continuous behavior.

**D. General rigidity in constrained exponential families.** Seek an abstract theorem with hypotheses: positive pivotal weight; swap likelihood ratio $e^{sZ}$; stationary equality of normalizers; nonconstant $Z$; a conserved conditional statistic giving common row sums; and a Hessian representation. Test exactly which assumptions are necessary, and whether alternative conservation laws can replace fixed multinomial sample size.

**E. Boundaries and controlled extensions.** Explore heterogeneous thresholds $t_i$, nonidentical rewards, dependent occupancy processes, random read budgets, and monotone functions of the full recovery vector. In these settings symmetry or positivity can fail; do not assert active-uniformity. For nonmonotone functions $\psi$, the present *proof* fails because pivotal weights can change sign, even if small examples happen to retain uniform optimizers.

**F. Connections to other user programs.** Test conditional-tilt signs in Poisson–binomial comparison and exponential-clock switching in Luce/CLIMB. Prioritize exact identities, counterexamples, and conditional lemmas over broad unproved analogies.

## 10. Suggested immediate prompts for a fresh AI context

1. **Adversarial proof check:** “Independently referee Theorem A and the full proof in Sections 2–4. Check score differentiation, stationary-normalizer equality, feasibility of both strict-convexity configurations, the endpoint $q=k_0$, the minimum-block Hessian identity, all equality cases, and whether any monotone-utility counterexample exists.”
2. **Discrete phases:** “Determine whether $V_q(m,t,k)$ has adjacent, unique, no-reentry support transitions in integer $m$. First prove or refute pairwise single crossings; inspect small exact counterexamples and lattice ties. Keep the continuous Gamma result separate.”
3. **General transfer lemma:** “Abstract the proof into a minimum-block rigidity theorem for swap-equivariant pivotal exponential families with a conserved statistic; find necessary conditions, rigorous examples, and counterexamples when conservation fails.”
4. **Paper implementation:** “Integrate the audited general fixed-read theorem into Paper I and its expected-terminal-cloud corollary into Paper II through small, independently auditable PRs; repair local-maximizer wording and update theorem status, README, references, and test coverage.”
5. **Novelty check:** “Survey classical and recent occupancy, coupon collector, multinomial threshold coverage, MDS/DNA storage, and Schur-convexity literature for a theorem equivalent to all-monotone-utility active-uniformity; distinguish known special cases from genuinely new claims.”

## 11. Notes to avoid misleading a new context

- **Do not conflate** exact fixed $m$ with independent Poisson/Gamma intensity allocation: active-uniformity is now proved for the former under Theorem A, but its **support phase ordering** is still open; the latter has its own analytical results in Paper I and II.
- **Do not weaken** the $k_0$ feasibility hypothesis when claiming every global maximizer is active-uniform. The $k=1$ pigeonhole ties supply counterexamples.
- **Do not say** every face barycenter is a local maximum; many are saddles or local minima.
- **Do not claim** individual pair sections are maximized by equalizing the pair; the proof does not depend on pairwise symmetrization.
- **Do not say** monotonicity is logically necessary for truth in every model; it is the clean sufficient condition supporting the positive pivotal tilt. Nonmonotone cases require new work.
- **Do not promote** informal computational counts from previous dialogue unless exact scripts or data can be produced and rerun.
- **Do not infer** novelty, manuscript publication, GitHub commits, or completed PRs from the proof alone.

**Bottom line:** The rigorous current advance is a generalized exact fixed-read optimizer theorem with a sharp pigeonhole exception class. The transportable mathematical idea is **pivotal exponential-tilt rigidity plus conservation-driven Hessian cancellation**. The leading open target is the **exact integer-read support staircase**, followed by an abstract rigidity lemma and careful transfers to other probabilistic models.
