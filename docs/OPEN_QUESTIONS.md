# Open questions after the first Hexagon editions

The two active GitHub manuscripts contain fourteen additional formally stated results beyond their public v1 editions. The December 2, 2026 supplementary research note, **Resolutions and Reductions for MDS Coverage Open Questions** ([PDF](../notes/mds_open_question_resolutions.pdf) · [LaTeX](../notes/mds_open_question_resolutions.tex)), establishes the further results recorded below. The supplement is separate from the two active paper sources. [Paper I v1](https://hexagonmath.org/2612.00173v1) and [Paper II v1](https://hexagonmath.org/2612.00174v1) preserve the original editions. Here $n$ is the number of types, $k$ is the number needed for recovery, $t$ is the common copy requirement and $m$ is the number of reads.

## Unresolved questions

| Problem | What the follow-up establishes | Remaining question |
|---|---|---|
| **File recovery with a fixed number of reads** | For every $n\ge k\ge2,t\ge2$, every maximizer is active-uniform at $m=kt+s$, $0\le s\le S_t$, with $S_t$ defined below. This includes the first four feasible budgets for every quota. Earlier sufficiently late full-uniformity results, the all-budget classification for $k=t=2,n\le6$, and the arbitrary-catalogue certificates through ten reads remain available. | Must every optimizer be active-uniform at general intermediate budgets outside the proved ranges? When does full uniformity take over? |
| **Fixed-read MDS support staircase** | Among uniform-support laws, the support winner is unique and nondecreasing for $kt\le m<(k+1)t$, with strict pairwise budget-ratio ordering. For $t=2,m=2k+2$, support unimodality and the unique global optimizer are also proved. Coprime support sizes, including adjacent sizes, never tie at any feasible integer budget when $k\ge2$. | Establish the all-budget support staircase, including uniqueness, ordering and possible skipped supports. Failure of concavity for the natural real-support interpolation does not refute the discrete conjecture. |
| **Mean reads or time to recovery** | With sufficiently large common Gamma shape and fixed $n,k$, the unique optimum up to permutation uses exactly $k$ equal rates. For $n=3,k=2$, shape two uses all three with mean $197/36$, whereas shape three uses two with mean $63/8$. | Which law minimizes the mean at intermediate shapes in general? Can unequal positive rates be necessary, and where do support changes occur as the shape varies? |
| **Unequal quotas, response curves and costs** | At sufficiently late fixed deadlines, the optimal sampling law with heterogeneous integer quotas is unique. The leading deviation from uniformity is of order $(\log m)/m$ and gives more mass to types with higher quotas. | Determine finite-budget allocations, including unequal resource costs, soft reconstruction probabilities and uncertainty in the realized sampling law. The simple quota model assumes independent draws of a known, controllable law. |
| **Large blocks and high reliability** | At fixed Gamma shape and fixed success level, when $k/n$ tends to a number strictly between zero and one, the optimal Gamma budget is known through its square-root correction with bounded remainder. The full-support transition is included. For deterministic reads the optimal probability throughout the critical window and the fixed-confidence read budget through its square-root term are now proved. Subexponentially small failure has a first-order budget law. | Obtain useful finite error bounds and individual adjacent crossings in growing-parameter regimes. For deterministic reads, what is the sharp correction at vanishing failure, or the optimal exponent when failure must be exponentially small? |
| **Does every support occur for the fixed-read expected count?** | At threshold two, every support is uniquely optimal at some integer budget, up to permutation, over any catalogue containing it. For all thresholds, adjacent real-budget crossings are unique and ordered, integer winners never move backward, and every sufficiently large support occurs. | For thresholds $t\ge3$, can an early support fail to win at any integer budget? Existing exact witnesses cover supports 1 through 80 for each threshold 3 through 8. |
| **Risk-sensitive terminal deficits** | For common Gamma shape above one, every optimizer is active-uniform or has exactly one light positive coordinate and equal remaining positive coordinates. The two-type, quota-two problem has a complete phase diagram for all $M,\theta>0$, including all ties; an unequal positive phase exists exactly when $M>8.402063023929755\ldots$. | Classify the phases for larger dimension or quota, using the new reduction to finitely many one-variable problems. Extend the analysis to heterogeneous costs and responses. |
| **Sharp Gamma inequality** | The exact shape-two minimum is $0.6339916229515583\ldots$. The normalized shape-one limit has unique minimum $0.6321461760496851\ldots$, giving $3/5\le C_*\le0.6321461760496851\ldots$ for the universal sharp constant. The upper bound is approached as $\tau\downarrow1$ at a fixed tail parameter. | Prove or refute that the shape-one limiting minimum is the universal sharp constant. Which other recovery responses meet the sufficient criterion for equal positive allocations? |

## December 2 research resolutions and their limits

The new allocation range is

```math
kt\le m\le kt+S_t,
\qquad
S_t=\max\left\{3,\left\lfloor\frac{\sqrt{24t+1}-5}{2}\right\rfloor\right\}.
```

Every maximizing law in this range is uniform on its positive support. For a surplus $s\ge4$, the sufficient condition is equivalently $t\ge\lceil(s+2)(s+3)/6\rceil$. The independent support theorem applies throughout $kt\le m<(k+1)t$. On the overlap, the global support winner is unique and nondecreasing with the read budget. In particular, the entire initial support window is globally resolved for quotas two, three and four. Quota two at $m=2k+2$ has a separate support-uniqueness proof. The new arguments do not assert general support uniqueness for $t=2,m=2k+3$ or $t=3,m=3k+3$.

For example, at $k=5,t=2,m=11$, every globally optimal law on any catalogue of size at least six is uniform on six types, with success probability $1925/34992$. The first-budget equality classification is also contained in the finite-part inducibility theorem cited in Paper I; the supplement supplies a direct recovery-model proof.

For the expected-count staircase at threshold two, the analytic bound $\rho q+h-1/4<b_q<\rho q+h+1/4$ holds for every $q\ge256$, where $e^\rho=1+\rho+\rho^2$ and $h=1+1/[2(\rho-1)]$. It forces every support $q\ge257$ to win at an integer budget. Exact rational comparisons provide the remaining witnesses for $1\le q\le256$. This is a complete proof for expected count at threshold two; it does not establish no skips for fixed-read MDS success.

For exponential deficit risk with two quota-two Poisson types, the budget thresholds are $M_0=2.512862417252339\ldots$ and $`M_*=8.402063023929755\ldots`$. As positive risk aversion increases, $`0\lt M\le M_0`$ always favors one active type; $`M_0\lt M\le M_*`$ passes directly from equal to one-type allocation; $M>M_*$ passes through an unequal positive phase. The note gives exact root definitions and every boundary tie. At $M=13,\theta=\log10000$, the unique unordered optimum is $(2.8415372838334606\ldots,10.1584627161665394\ldots)$.

For the Gamma question, $`C_*`$ denotes the infimum of the elasticity product divided by $`\tau-1`$ over all $`\tau>1`$ and positive tail parameters. The shape-one limit supplies an upper bound on this infimum, not a matching universal lower bound. The candidate equality $`C_*=0.6321461760496851\ldots`$ remains unproved. An exact shape-two example also excludes $2/\pi$ as a universal lower constant.

## Exact and asymptotic file recovery

With two double recoveries the peak probability is attained on equal weights. The support size at each budget is given below for any $2\le n\le6$, capped at the available number of types. All laws tie at zero success for fewer than four reads.

| Reads | 4–5 | 6–7 | 8–10 | 11–14 | 15 onward |
|---|---|---|---|---|---|
| Optimal number of active types, capped at $n$ | 2 | 3 | 4 | 5 | 6 |

For arbitrary catalogue size, the short-budget proof decomposes a sampling law into uniform laws on nested supports. The conditional probability is separately affine in each reciprocal support size. This allows a finite certificate at any fixed read count. Through ten reads it gives unique winners for every feasible $k,t\ge2$. For instance, at nine reads with any three double recoveries, the optimal law uses five equal probabilities when five or more types are available. [Short-budget certificate](../scripts/check_short_read_budgets.py)

For a general proportional block the fixed-read theorem optimizes over every sampling law. Let $F(x)$ denote the probability that a Poisson variable of mean $x$ reaches the copy quota, and let $\rho$ maximize $F(x)/x$. At $m$ reads, giving equal probabilities to approximately $\min(n,m/\rho)$ types attains the limiting optimal success probability through the transition window. Conditioning on the exact number of reads reduces the variance relative to independent Poisson counts. The confidence-dependent square-root correction in Paper I includes this reduction. A finite system may have a different optimal support.

For a 100-type block with quota two, the [exact calculator](../scripts/fixed_read_recovery.py) gives the following 99% examples. Each probability uses the full joint multinomial distribution. The lower limits use the necessary condition that mean recovered count exceeds or equals 0.99 times the target. The upper limits are feasible. For both rows the stated read budget is minimal among all equal-support laws.

| Required types | Reads necessary under every law | Reads sufficient | Active types in best equal-support law at that budget | File success |
|---|---|---|---|---|
| 40 | At least 133 | 154 | 82 | 0.99175848 |
| 80 | At least 294 | 347 | 100 | 0.99021661 |

For instance, run `python scripts/fixed_read_recovery.py 100 347 80 2 --equal-support 100` for the exact fraction. For small blocks omit `--equal-support` to seek a global certificate. For a case left unresolved by the coefficient comparison, `--denominator N` additionally evaluates a sorted rational grid with an explicit upper error bound. Raising $N$ makes this latter interval arbitrarily narrow at increasing computational cost. The all-budget induction for four to six types uses [a separate polynomial certificate](../scripts/check_fixed_phase_certificates.py).

## Priorities for DNA storage

1. **Fixed-budget file failure.** For an outer MDS code, any $k$ correctly reconstructed strands suffice. A directly usable target is the least integer read count at which the failure probability is at most a specified tolerance, with a finite-block estimate. The expected number of recovered strands alone cannot determine that probability. [Bar-Lev et al.](https://arxiv.org/abs/2305.05656)
2. **Uneven strand abundance and reconstruction reliability.** Distinguish the nominal allocation from the sampling law actually realized by a pool. A robust calculation would propagate measured abundance uncertainty and strand-level reconstruction curves through to file success. Large experimental pools exhibit substantial synthesis and amplification bias, and coverage models fitted to data give a practical benchmark. [Chen et al.](https://www.nature.com/articles/s41467-020-16958-3) · [Cao, Zhou and Chen](https://pmc.ncbi.nlm.nih.gov/articles/PMC13280955/)
3. **Mean reads to successful decoding.** This matters for a readout that can stop when the file is recoverable. It is also a natural way to compare the read cost of different allocations at a fixed code rate. Recent work studies how to allocate coding redundancy across two codes for average read depth. [Dupraz et al.](https://arxiv.org/abs/2611.38816)

These priorities are judgments about the storage application. Individual early support skips and the sharp Gamma constant matter more directly to the mathematical classification.

## Literature and verification

Brown and Ross optimize expected collection time with prescribed quotas for all types. Olkin covers the classical common-quota, all-type multinomial endpoint. Zderzhikov and Shabanov optimize collection of all types under group draws. Long's residual-mass transform order concerns first discoveries. Kleiner studies disappearance before first observation. These are relevant comparisons for the new questions. The arXiv and Hexagon searches found no published resolution of the general intermediate multi-copy partial-recovery questions. [Brown and Ross](https://doi.org/10.1017/jpr.2016.51) · [Olkin](https://doi.org/10.1093/biomet/59.2.303) · [Zderzhikov and Shabanov](https://arxiv.org/abs/2611.38970) · [Long](https://hexagonmath.org/2612.00065v1) · [Kleiner](https://doi.org/10.3390/math14203729)

The [polynomial checks](../scripts/check_three_type_certificates.py) reproduce the finite integer identities used in the three-type proofs. The [crossing and quota diagnostics](../scripts/check_followup_limits.py) verify finite instances of the asymptotic results. The two manuscript sources and the supplementary note contain the analytic proofs. There is no proof-assistant formalization.

The supplement's reproducible checks cover the [initial support window](../scripts/check_initial_window.py), [pair-conditioning identities and coefficient bounds](../scripts/check_pair_conditioning.py), [second-feasible arbitrary-law formula](../scripts/check_second_feasible.py), and [quota-two support supplement](../scripts/check_two_surplus_support.py). The [threshold-two expected-count certificate](../scripts/check_expected_count_threshold_two.py) is the exact finite component of its no-skips proof. The [risk checks](../scripts/check_risk_results.py) and [Gamma checks](../scripts/check_gamma_results.py) verify symbolic identities and illustrate exact root characterizations. The other finite comparisons are diagnostics supporting separate analytic proofs; their parameter grids do not establish continuum optimizer claims.
