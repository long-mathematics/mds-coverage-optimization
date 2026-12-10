# Adaptive sampling and one-round layouts

## 1. We can strengthen their MDS optimality theorem dramatically

Their Lemma II.5 is already pathwise: if one generator matrix has at least as large a rank as another on **every observed coordinate set**, its recovery time is no worse under the common sampled-index trajectory. For an MDS matrix,

```math
\mathop{\mathrm{rank}}\nolimits(G_{\rm MDS}|_J)=\min\{|J|,k\}
\ge \mathop{\mathrm{rank}}\nolimits(G|_J)
```

for every $J$.

Nothing about that argument actually requires synchronous uniform sampling.

This gives:

### Adaptive distribution-free MDS theorem

Fix arbitrary strand abundances, container-dependent distributions, erasure laws, and any nonanticipating strategy that chooses which container to read next from the observed history. Assume only that the physical index/erasure process does not depend on the codeword values themselves.

Then for every rank-$`k`$ code $G$,

$$
\boxed{\tau_{\rm MDS}\le \tau_G\quad\text{pathwise}}
$$

under the same policy.

Moreover, even allowing the scheduler to be optimized separately for each code,

$$
\boxed{
\inf_{\pi}\mathbb E\tau_{\rm MDS}^{\pi}
\le
\inf_{\pi}\mathbb E\tau_G^{\pi}.
}
$$

Proof: take an optimal or $\varepsilon$-optimal policy for $G$, run the exact same index-history policy with the MDS code, and couple every physical read. On every history, whenever $G$ spans, MDS already spans.

So their fixed-partition MDS theorem actually survives:

- unequal strand abundances;
- asynchronous querying;
- adaptive container selection;
- different rates;
- independent erasures;
- arbitrary history-dependent scheduling.

That is a clean resolution of the **code-optimality part** of Open Problem 4, much broader than our previous statement. Their paper currently proves MDS optimality for every fixed partition in the synchronous uniform model.

I think this theorem should definitely be included.

---

## 2. We can solve heterogeneous sequencing costs/rates and erasures exactly

Our adaptive-uniform calculation extends almost for free.

Suppose container $i$:

- contains $n_i$ equiprobable strands;
- has already yielded $r_i$ distinct strands;
- a read costs $c_i>0$;
- an attempted read survives erasure with probability $\eta_i$.

Then an attempt produces a **new usable strand** with probability

```math
s_i(r_i)
=
\eta_i\frac{n_i-r_i}{n_i}.
```

The expected cost of obtaining the next distinct usable strand from that container is therefore

```math
\boxed{
w_{i,r_i}
=
\frac{c_i n_i}{\eta_i(n_i-r_i)}.
}
```

Bellman's equation again collapses to a deterministic shortest-path problem:

```math
V(r)
=
\min_i\left\{
\frac{c_i n_i}{\eta_i(n_i-r_i)}
+
V(r+e_i)
\right\}.
```

Since for fixed $i$,

```math
w_{i,0}\lt w_{i,1}<\cdots\lt w_{i,n_i-1},
```

the prefix constraint is automatic.

Hence:

```math
\boxed{
V(0)=
\text{sum of the }k\text{ smallest numbers in }
\left\{
\frac{c_i n_i}{\eta_i(n_i-j)}
:
0\le j\lt n_i
\right\}_{i=1}^{M}.
}
```

And the optimal policy is simply

$$
\boxed{
\text{choose a container minimizing }
\frac{c_i n_i}{\eta_i(n_i-r_i)}.
}
$$

If $c_i=1/\lambda_i$, this handles heterogeneous mean sequencing rates $\lambda_i$. If $\eta_i=1$, it is the rate/cost model without erasures.

Thus three things the authors mention together as open—**asynchronous reads, different rates, and erasures**—have an exact MDS solution in the uniform-abundance case. The paper explicitly identifies all three as future directions.

That materially improves the result.

---

## 3. There is an exact coding-theoretic reformulation of their balanced one-round-perfect problem

Their Open Problem 1 asks, among other things, which codes admit balanced one-round-perfect layouts.  They prove the hyperplane characterization:

$$
(G,\mathcal P)\text{ is one-round-decodable}
$$

iff every hyperplane misses at least one container completely.

Translate a hyperplane as

$$
H_x=\ker x,\qquad x\ne0.
$$

The corresponding codeword is

$$
c=xG.
$$

A coordinate $j$ lies outside $H_x$ exactly when $c_j\ne0$. Therefore their criterion is equivalent to:

```math
\boxed{
\forall\,0\ne c\in C,\quad
\exists i\quad P_i\subseteq\mathop{\mathrm{supp}}\nolimits(c).
}
```

This is a useful exact reformulation.

It immediately gives a new obstruction. If the prescribed container sizes are

$$
n_1,\ldots,n_M,
$$

then

$$
\boxed{
d(C)\ge \min_i n_i
}
$$

is necessary for one-round decodability.

For a balanced $k$-partition, assuming $k\mid n$,

$$
\boxed{
d(C)\ge\frac nk.
}
$$

That does not completely characterize balanced one-round-perfect codes—the paper correctly says that remains open—but it converts the question into a very concrete **support-covering problem for the codeword supports**. This suggests bringing generalized Hamming weights and blocking-set techniques into the problem.

I would pursue this farther. There are likely stronger inequalities involving $d_r(C)$, not just $d_1=d(C)$.

---

## 4. Their simplex intermediate-container problem can be reduced to one sharp finite-horizon inequality

This is, in my view, the best remaining hard problem in the paper.

They have eliminated almost every parameter regime by integrality. The only unresolved ones are essentially

$$
M\mid k
$$

for arbitrary $q$, and

$$
q=2,\qquad M\mid(k+1),
$$

with two small cases handled separately by their codimension-two argument.

We can sharpen the target dramatically.

Write the simplex single-container expectation as

```math
E[C_{\rm simp}]
=
k+C_q^{(k)}.
```

### Case $M\mid k$

Put

$$
r=\frac{k}{M}.
$$

Since $\tau\ge r$,

$$
E\tau
\ge
r+\Pr(\tau>r).
$$

Therefore

$$
M E\tau
\ge
k+M\Pr(\tau>r).
$$

Consequently, to prove that **no intermediate layout can beat the single-container simplex code**, it suffices to establish

$$
\boxed{
\Pr_{\mathcal P}(\tau>k/M)
\ge
\frac{C_q^{(k)}}{M}
}
\tag{*}
$$

for every $M$-partition $\mathcal P$.

That is much simpler than comparing the full infinite expectations.

### Binary $M\mid(k+1)$

Now

$$
r=\frac{k+1}{M},
$$

so

$$
ME\tau
\ge
k+1+M\Pr(\tau>r).
$$

It is enough to prove

$$
\boxed{
\Pr_{\mathcal P}(\tau>(k+1)/M)
\ge
\frac{C_2^{(k)}-1}{M}.
}
\tag{**}
$$

So the whole remaining simplex question reduces to a **single fixed-horizon projective-dependence inequality**.

That is a much better target.

Their Appendix C already points toward it: they lower-bound failure through codimension-one contributions and control codimension-two intersections for the two smallest exceptional cases.

The natural next move is therefore not another ad hoc estimate. It is a **full Möbius–Bonferroni hierarchy**:

```math
\Pr(\tau>r)
=
\sum_{c=1}^{k}
(-1)^{c-1}q^{\binom c2}
\sum_{\mathop{\mathrm{codim}}\nolimits U=c}
\rho_U^{\,r}.
```

Their exact formula already supplies this subspace-lattice expansion.

One should bound the first $2s$ codimension levels simultaneously using:

```math
\sum_{\mathop{\mathrm{codim}}\nolimits U=c}\rho_U
```

and convexity/power-mean estimates, rather than stopping after codimension two. I think this has a realistic chance of proving (*) and (**) uniformly.

This is the paper-internal result I would attack next.

---

## 5. Another very attractive target: optimal MDS container sizes

For an MDS code, the identities of strands inside a container do not matter; only

$$
(n_1,\ldots,n_M)
$$

matters. The paper specializes much of its analysis to balanced containers, but does not establish the general finite-$`n`$ statement that balancing the sizes is optimal.

There is a very precise lemma which would settle it.

Let $D_n(t)$ be the number of distinct coupons observed after $t$ uniform draws from $n$ coupons.

If one can prove, whenever $a+1\le b-1$,

```math
\boxed{
D_a(t)+D_b(t)
\;\le_{\rm st}\;
D_{a+1}(t)+D_{b-1}(t)
}
\tag{B}
```

for every $t$, with the two variables on either side independent, then repeated Robin-Hood transfers prove:

> Among all size vectors $n_1+\cdots+n_M=n$, the most balanced vector stochastically minimizes the MDS recovery time.

That would give the exact finite-size theorem

$$
\boxed{
(n_i)\text{ as equal as possible}
\quad\Longrightarrow\quad
\tau\text{ stochastically minimal}.
}
$$

The occupancy law is

```math
\Pr(D_n(t)=d)
=
S(t,d)\frac{(n)_d}{n^t},
```

so (B) looks like a total-positivity/likelihood-ratio problem involving Stirling numbers. There is substantial classical total-positivity machinery for Stirling arrays.

I have **not proved (B)** here, so I would label it a target lemma, not a result. But structurally it is unusually promising.

If it falls, it solves an entire MDS layout-design problem rather than just an asymptotic regime.

---

## 6. The noisy $t\ge2$ extension is probably the best use of our new technique

For ordinary $t=1$, classical coupon-collector Schur convexity already handles much of the abundance question.

For a strand requiring $t\ge2$ usable reads, however, the handoff's theorem becomes genuinely relevant. For

```math
R_i=\#\{j:C_{ij}\ge t\},
```

conditioning on all other containers turns MDS success into a nondecreasing utility of $R_i$. Therefore every substantive within-container optimizer is uniform on its active support. That is exactly the supplied active-uniformity theorem.

Thus the continuous abundance optimization becomes

```math
\boxed{
(q_1,\ldots,q_M)\in
\{1,\ldots,n_1\}\times\cdots\times\{1,\ldots,n_M\},
}
```

a finite support-size optimization, with the exceptional pigeonhole cases explicitly classified.

This is where the new pivotal-tilt method contributes something substantially beyond old coupon-collector theory. Its transferable mechanism is the positive pivot, exact exponential swap tilt, conservation law and structured Hessian contradiction.
