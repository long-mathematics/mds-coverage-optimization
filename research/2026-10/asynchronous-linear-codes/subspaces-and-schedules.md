# Subspace masses under exogenous schedules

## 1. An exact asynchronous master formula for arbitrary linear codes

This is stronger than the MDS-only extension we discussed.

Let container $i$ have an arbitrary sampling law $p_i$ on its stored columns, and define its subspace mass

```math
\pi_i(U)=\Pr\{g_{\text{sampled from }i}\in U\}.
```

Let

$$
N(t)=(N_1(t),\ldots,N_M(t))
$$

be **any exogenous random vector of numbers of reads obtained from the containers by time $t$**. It may be deterministic, asynchronous, unequal, random, correlated across containers, etc.; the only requirement is that the read-count process be independent of the identities subsequently sampled.

Define its joint probability-generating function

```math
G_t(z_1,\ldots,z_M)
=
\mathbb E\prod_{i=1}^M z_i^{N_i(t)}.
```

Then for every proper subspace $U<\mathbb F_q^k$,

```math
\Pr(V_t\subseteq U)
=
G_t\bigl(\pi_1(U),\ldots,\pi_M(U)\bigr).
```

The paper's Möbius identity says that failure to span is the alternating subspace-lattice sum.  Therefore:

```math
\boxed{
\Pr(\tau>t)
=
\sum_{U<\mathbb F_q^k}
(-1)^{d(U)-1}q^{\binom{d(U)}2}
G_t\bigl(\pi_1(U),\ldots,\pi_M(U)\bigr),
}
```

where $`d(U)=\mathop{\mathrm{codim}}\nolimits U`$.

### Proof

Condition on $N(t)=n$. All observations lie in $U$ with probability

$$
\prod_i\pi_i(U)^{n_i}.
$$

Average over $N(t)$, giving $G_t(\pi_1(U),\ldots,\pi_M(U))$, and insert this into the paper's pointwise $q$-binomial Möbius identity. QED.

This is an **exact distribution formula for arbitrary codes and arbitrary exogenous asynchronous schedules**.

The original paper corresponds merely to

$$
N_1(t)=\cdots=N_M(t)=t,
$$

so

$$
G_t(z)=\prod_i z_i^t
$$

and one recovers their

$$
\rho_U^t,
\qquad
\rho_U=\prod_i\pi_i(U).
$$

Their current exact formula is derived precisely from this containment probability and Möbius inversion.

That already resolves a considerable fraction of Open Problem 4 at the **arbitrary-code** level.

---

## 2. Continuous-time sequencing has a closed form

Take independent Poisson sequencers with rates

$$
\lambda_1,\ldots,\lambda_M.
$$

Then

```math
N_i(t)\sim\mathop{\mathrm{Poisson}}\nolimits(\lambda_i t),
```

so

```math
G_t(z)
=
\exp\left(
-t\sum_i\lambda_i(1-z_i)
\right).
```

Hence

```math
\boxed{
\Pr(\tau>t)
=
\sum_{U\lt F_q^k}
\mu(U)
\exp\left[
-t\sum_i\lambda_i(1-\pi_i(U))
\right],
}
```

with

$$
\mu(U)=(-1)^{d(U)-1}q^{\binom{d(U)}2}.
$$

Integrating gives the exact expected recovery time:

```math
\boxed{
\mathbb E\tau
=
\sum_{U\lt F_q^k}
\frac{\mu(U)}
{\sum_i\lambda_i(1-\pi_i(U))}.
}
```

This handles simultaneously:

- asynchronous sampling;
- different sequencing rates;
- nonuniform strand abundances;
- arbitrary linear codes;
- arbitrary layouts.

The paper explicitly names unequal abundances and different sequencing rates as open extensions.

### Erasures

If a read from container $i$ survives independently with probability $\eta_i$, simply thin the Poisson process:

$$
\lambda_i\longmapsto\lambda_i\eta_i.
$$

Thus

```math
\boxed{
\mathbb E\tau
=
\sum_U
\frac{\mu(U)}
{\sum_i\lambda_i\eta_i(1-\pi_i(U))}.
}
```

Even strand-dependent erasure probabilities are straightforward. If strand $j$ in container $i$ is sampled with probability $p_{ij}$ and survives with probability $\eta_{ij}$, define

```math
\Lambda_i(U)
=
\lambda_i
\sum_{\substack{j\in P_i\\g_j\notin U}}
p_{ij}\eta_{ij}.
```

Then

```math
\boxed{
\Pr(\tau>t)
=
\sum_U\mu(U)e^{-t\sum_i\Lambda_i(U)},
\qquad
\mathbb E\tau
=
\sum_U\frac{\mu(U)}{\sum_i\Lambda_i(U)}.
}
```

That is a fairly comprehensive answer to the **nonadaptive** portion of Open Problem 4.

---

# 3. The block pivotal theorem should be stated in its full form

Our supplied theorem should not be presented merely as an MDS corollary.

Let independent blocks satisfy

```math
C^{(a)}
\sim
\mathop{\mathrm{Multinomial}}\nolimits
(m_a;p^{(a)}),
```

with potentially different thresholds $t_a$, and define

```math
R_a
=
\#\{j:C^{(a)}_j\ge t_a\}.
```

Let

$$
\Psi(R_1,\ldots,R_M)
$$

be **any coordinatewise nondecreasing utility**.

Then, fixing all blocks except $a$,

```math
\psi_a(r)
=
\mathbb E[
\Psi(R_1,\ldots,R_{a-1},r,R_{a+1},\ldots,R_M)
]
```

is nondecreasing.

Consequently the pivotal-tilt theorem applies separately to each block.

### Multi-block active-uniformity theorem

At a global maximizer, every block for which there is a feasible positively rewarded second-or-higher recovery level has

```math
\boxed{
p^{(a)}
=
u_{q_a}
}
```

up to a permutation of coordinates.

Thus the continuous optimization

$$
\prod_a\Delta_{n_a}
$$

collapses to the finite problem

$$
(q_1,\ldots,q_M).
$$

The exceptional blocks are exactly the constant/pigeonhole regimes already classified in the handoff.

This covers far more than MDS decoding:

- arbitrary monotone penalties/rewards for recovered-strand profiles;
- unequal thresholds $t_a$;
- randomized decoding thresholds;
- reliability constraints;
- factorial moments;
- multi-tier storage objectives.

The mechanism remains the handoff's

$$
\text{positive pivot}
\to
\text{swap tilt}
\to
\text{conditional ordering}
\to
\text{conservation}
\to
\text{curvature}.
$$



So I would elevate this to an abstract **blockwise pivotal exponential-family rigidity theorem**.

---

# 4. The adaptive theorem also has a much broader abstraction

Our MDS greedy scheduler is one instance of a simple general scheduling theorem.

Suppose subsystem $i$ is in state $r$, and one attempt:

- costs $c_i$;
- advances $r\to r+1$ with probability $s_{i,r}$;
- otherwise leaves the state unchanged.

Assume the marginal expected passage costs

```math
w_{i,r}
=
\frac{c_i}{s_{i,r}}
```

are nondecreasing in $r$.

Stop after $k$ total advances.

Then Bellman's equation is

```math
V(r_1,\ldots,r_M)
=
\min_i
\left\{
w_{i,r_i}
+
V(r+e_i)
\right\}.
```

Since each chain $w_{i,0},w_{i,1},\ldots$ is ordered, the prefix constraints are automatic.

### Geometric-ladder scheduling theorem

```math
\boxed{
V(0)=
\text{sum of the }k\text{ smallest numbers among all }
\{w_{i,r}\}.
}
```

And an optimal policy always chooses the currently smallest $w_{i,r_i}$.

Uniform coupon discovery has

$$
s_{i,r}=\eta_i\frac{n_i-r}{n_i},
$$

hence

```math
w_{i,r}
=
\frac{c_i n_i}
{\eta_i(n_i-r)}.
```

So rates, erasures and costs all fall under one theorem.

This is a useful independent abstraction: a **monotone geometric-ladder scheduling calculus**.

---

# 5. There is also a new theorem for their first open problem

The paper asks which codes admit **balanced one-round-perfect layouts**.  Their exact characterization says a layout is one-round-perfect iff for every hyperplane $H$, some container contains no column in $H$.

That immediately gives a general incidence obstruction that the paper does not appear to exploit.

Let block $P_i$ have column-span rank

$$
r_i=\dim\langle G_i\rangle.
$$

Let $A_i$ be the set of hyperplanes avoiding every column of $P_i$.

Choose $r_i$ independent columns from $P_i$. A hyperplane avoiding the entire block must in particular avoid those $r_i$ independent vectors.

After choosing coordinates in which those vectors are $e_1,\ldots,e_{r_i}$, a nonzero functional defining such a hyperplane must have its first $r_i$ coefficients nonzero. Therefore

$$
|A_i|
\le
q^{k-r_i}(q-1)^{r_i-1}.
$$

Since a one-round-perfect layout requires the $A_i$'s to cover **all**

$$
[k]_q=\frac{q^k-1}{q-1}
$$

hyperplanes, we obtain:

### Hyperplane-cover rank obstruction

$$
\boxed{
[k]_q
\le
\sum_{i=1}^M
q^{k-r_i}(q-1)^{r_i-1}.
}
\tag{H}
$$

This is a genuine structural necessary condition for one-round perfection.

---

## 6. For projective codes this becomes a size-only obstruction

If $G$ is projective, a rank-$`r`$ block can contain at most

```math
[r]_q
=
\frac{q^r-1}{q-1}
```

columns.

Thus if block $i$ has size $n_i$,

```math
r_i\ge
\ell_q(n_i)
:=
\min\{r:[r]_q\ge n_i\}.
```

Since

$$
q^{k-r}(q-1)^{r-1}
$$

decreases with $r$, (H) yields

$$
\boxed{
[k]_q
\le
\sum_i
q^{k-\ell_q(n_i)}
(q-1)^{\ell_q(n_i)-1}.
}
\tag{H'}
$$

This directly attacks the paper's question about **balanced one-round-perfect projective layouts**.

### Simplex consequence

For a $k$-dimensional simplex code,

$$
n=[k]_q.
$$

Suppose a balanced $M$-partition exists, with $M\mid[k]_q$, and set

$$
D=\lceil\log_qM\rceil.
$$

Each block has size $[k]_q/M$, and

$$
[k-D]_q
<
\frac{[k]_q}{M},
$$

so every block has rank at least

$$
k-D+1.
$$

Therefore one-round perfection would require

$$
\boxed{
[k]_q
\le
M q^{D-1}(q-1)^{k-D}.
}
\tag{S}
$$

For fixed $q,M$,

$$
\frac{M q^{D-1}(q-1)^{k-D}}{[k]_q}
\longrightarrow0.
$$

Hence:

$$
\boxed{
\text{For every fixed }q,M,\text{ sufficiently high-dimensional simplex codes admit no balanced one-round-perfect }M\text{-layout.}
}
$$

That is a clean new partial answer to Open Problem 1.

For $q=2$, (S) simplifies strikingly:

$$
2^k-1
\le
M2^{D-1}.
$$

Thus balanced one-round perfection is ruled out as soon as

$$
2^k-1>M2^{\lceil\log_2M\rceil-1}.
$$

The paper currently illustrates balanced nonexistence with a special $RM(1,3)$ plane-counting argument; this rank-incidence theorem gives a systematic general obstruction.

---

# 7. We can sharpen their small-field code problem too

Their Lemma II.5 assumes

```math
\mathop{\mathrm{rank}}\nolimits G|_J
\ge
\mathop{\mathrm{rank}}\nolimits\widetilde G|_J
\qquad
\forall J\subseteq[n]
```

and then obtains pathwise stopping-time domination.

For a **fixed sampling architecture**, this is stronger than necessary.

Let $\mathcal R$ be the family of index sets that can actually occur with positive probability under the prescribed schedule.

Then the identical coupling proof gives:

### Reachable-set rank dominance

If

```math
\boxed{
\mathop{\mathrm{rank}}\nolimits G|_J
\ge
\mathop{\mathrm{rank}}\nolimits\widetilde G|_J
\qquad
\forall J\in\mathcal R,
}
```

then

$$
\tau_G\le\tau_{\widetilde G}
\quad\text{pathwise}.
$$

For the synchronous distributed model, every nonempty-time observed set intersects every container, so the relevant rank order is only on those **partition-reachable subsets**.

That suggests replacing global MDS with a weaker notion:

$$
\boxed{\text{$\mathcal P$-MDS / schedule-MDS}}
$$

meaning rank-maximal only on subsets the physical sampling system can produce.

This is potentially the right framework for Open Problem 2 over small fields. The paper itself notes non-MDS codes can already tie MDS under some partitions.  This theorem explains why: global MDS independence is unnecessary when the architecture forbids most troublesome subsets.

So the small-field problem becomes a matroid question:

> Find $q$-representable matroids maximizing rank only on the reachable-set family generated by the container architecture.

That is much more tractable than asking for an ordinary MDS code.

---

# 8. The simplex intermediate-$`M`$ problem is where the next new calculus should go

The paper's remaining sharp problem is:

$$
M\mid k,
$$

and, for $q=2$,

$$
M\mid(k+1).
$$

Those are exactly the regimes left open in their simplex analysis.

Their exact expansion is

```math
\Pr(\tau>t)
=
\sum_{d=1}^k
(-1)^{d-1}q^{\binom d2}
Z_{d,t},
\qquad
Z_{d,t}
=
\sum_{\mathop{\mathrm{codim}}\nolimits U=d}\rho_U^t,
```

and Appendix C truncates it after codimension two:

$$
\Pr(\tau>t)\ge X_t-qY_t.
$$


This is precisely where I think we should create a second transfer calculus:

$$
\boxed{\text{subspace-mass transfer calculus}.}
$$

For a layout,

```math
\rho_U
=
\prod_i
\frac{|P_i\cap U|}{|P_i|}.
```

Swapping $g\in P_a$ with $h\in P_b$ changes only those $U$ containing exactly one of $g,h$. If

$$
A=|P_a\cap U|,
\qquad
B=|P_b\cap U|,
$$

then when $g\in U,h\notin U$,

$$
(A,B)\mapsto(A-1,B+1),
$$

and

```math
(A-1)(B+1)-AB
=
A-B-1.
```

So there is an **exact discrete transfer sign rule**.

This is the layout analogue of our probability-transfer identity:

- abundance optimization wants **equalization**;
- optimal layout geometry often wants **polarization**, pushing some intersection counts to zero so a block avoids a bad hyperplane completely.

That seems to be the conceptual duality underlying the paper.

The next target should be a theorem saying that any optimal simplex partition can be successively transferred into a highly structured intersection profile, perhaps a flag-like or few-level profile. Once that structural reduction is established, the remaining $M\mid k$ cases may become finite-dimensional.

---

# 9. A higher-codimension hierarchy should improve Appendix C

Their codimension-two analysis is not intrinsic to the problem. The exact Möbius expansion naturally yields truncations at every depth:

$$
B_{2s}(t)
\le
\Pr(\tau>t)
\le
B_{2s+1}(t),
$$

where

```math
B_r(t)
=
\sum_{d=1}^r
(-1)^{d-1}
q^{\binom d2}
Z_{d,t}.
```

The real task is therefore to control

```math
Z_{d,t}
=
\sum_{\mathop{\mathrm{codim}}\nolimits U=d}\rho_U^t
```

uniformly over partitions.

The paper already computes incidence moments at $d=1,2$.  We should derive, for all $d$,

```math
\sum_{\mathop{\mathrm{codim}}\nolimits U=d}\rho_U,
```

and preferably the first two or three moments of the $\rho_U$'s, from Gaussian-binomial incidence counts.

Then convexity gives bounds on $Z_{d,t}$.

That could turn their two exceptional hand computations into a uniform proof of the remaining simplex regimes.

I regard this as the highest-value unresolved mathematical target in the paper.

---
