# Open questions after the first Hexagon editions

The current GitHub manuscripts contain fourteen additional formally stated results. [Paper I v1](https://hexagonmath.org/2612.00173v1) and [Paper II v1](https://hexagonmath.org/2612.00174v1) preserve the original editions. In the questions below, $n$ is the number of types, $k$ is the number needed for recovery, $t$ is the common copy requirement and $m$ is the number of reads.

## Unresolved questions

| Problem | What the follow-up establishes | Remaining question |
|---|---|---|
| **File recovery with a fixed number of reads** | At the first feasible deadline the optimal value is known. For fixed $n,k,t$, $k\ge2$, the uniform law on all types is the unique optimizer at sufficiently late deadlines. For $k=t=2$ and up to six types, every budget and equality case is classified. For any catalogue size, all feasible common-quota cases with $k,t\ge2$ and at most ten reads are also classified. For arbitrary finite parameters the calculator gives certified bounds and can establish exact optima. | For general $1<k<n$, $t>1$ and intermediate $m$, must an optimizer be uniform on its active types? Which supports win, which laws tie, and when does full uniformity take over? |
| **Mean reads or time to recovery** | With sufficiently large common Gamma shape and fixed $n,k$, the unique optimum up to permutation uses exactly $k$ equal rates. For $n=3,k=2$, shape two uses all three with mean $197/36$, whereas shape three uses two with mean $63/8$. | Which law minimizes the mean at intermediate shapes in general? Can unequal positive rates be necessary, and where do support changes occur as the shape varies? |
| **Unequal quotas, response curves and costs** | At sufficiently late fixed deadlines, the optimal sampling law with heterogeneous integer quotas is unique. The leading deviation from uniformity is of order $(\log m)/m$ and gives more mass to types with higher quotas. | Determine finite-budget allocations, including unequal resource costs, soft reconstruction probabilities and uncertainty in the realized sampling law. The simple quota model assumes independent draws of a known, controllable law. |
| **Large blocks and high reliability** | At fixed Gamma shape and fixed success level, when $k/n$ tends to a number strictly between zero and one, the optimal Gamma budget is known through its square-root correction with bounded remainder. The full-support transition is included. For deterministic reads the optimal probability throughout the critical window and the fixed-confidence read budget through its square-root term are now proved. Subexponentially small failure has a first-order budget law. | Obtain useful finite error bounds and individual adjacent crossings in growing-parameter regimes. For deterministic reads, what is the sharp correction at vanishing failure, or the optimal exponent when failure must be exponentially small? |
| **Does every support occur for the fixed-read expected count?** | Each adjacent crossing of the real-budget interpolation is unique and ordered. Integer-budget winners never move backward. Each sufficiently large support wins strictly at some integer budget. | For a given threshold, can an early support fail to win at any integer budget? Exact integer witnesses cover supports 1 through 80 for each threshold 2 through 8. |
| **Risk-sensitive terminal deficits** | For two Poisson types with threshold two, total intensity 13 and risk parameter $\log 10000$, every optimizer of the exponential deficit moment has two unequal positive intensities. | Characterize the unequal optimizers and the transition from equal to unequal allocations as the risk parameter or budget varies. |
| **Sharp Gamma inequality** | For common shape $\tau>1$ the product of the two Gamma tail-ratio elasticities lies strictly between $3(\tau-1)/5$ and $\tau-1$. | What is the sharp universal lower constant, and which parameter sequences approach it? Which other recovery responses meet the sufficient criterion for equal positive allocations? |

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

The [polynomial checks](../scripts/check_three_type_certificates.py) reproduce the finite integer identities used in the three-type proofs. The [crossing and quota diagnostics](../scripts/check_followup_limits.py) verify finite instances of the asymptotic results. Analytic proofs are in the two manuscript sources. There is no proof-assistant formalization.
