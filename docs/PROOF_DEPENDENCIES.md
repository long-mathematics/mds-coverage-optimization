# Proof dependencies and audit order

Stable labels are canonical; printed numbers are generated independently in each paper.

## Paper I

1. Gamma integral representations `eq:mds-gamma-P-integral`, `eq:mds-gamma-Q-integral` give derivative signs, tail-ratio differential equations, and endpoint limits.
2. `eq:mds-gamma-riccati` -> `lem:gamma-tail-ratio-bound` -> `lem:scaled-tail-auxiliary-monotonicity`.
3. `lem:support-shadow-kkt-general` -> `lem:pair-shadow-reduction`. Separately, Bernoulli-convolution log-concavity gives `lem:pair-shadow-monotonicity`.
4. `lem:general-marginal-ratio-shape` and the shadow monotonicity give `prop:no-three-active-levels` and `prop:two-level-one-small`.
5. `lem:one-small-critical-equation` and the two slope inequalities give `prop:no-one-small-local-max` by a positive feasible second variation.
6. Endpoint faces `lem:mds-endpoint-cases`, compactness, and the preceding exclusions give the shape > 1 part of `thm:gamma-active-uniform`. The proof treats shapes < 1 and = 1 separately, including activation of zero coordinates.
7. `thm:full-mds-active-uniform` is the integer-shape specialization; `thm:facewise-active-uniform-maximum` is a dimensional specialization.
8. The small-depth expansion `prop:mds-small-depth`, leading-support localization `prop:mds-leading-localization`, and large-depth tail `prop:mds-large-depth` provide fixed-parameter endpoint information. Their support-curve calculations do not require a global crossing theorem. The Hessian result remains a separate local statement.
9. The decreasing hazard elasticity already established in the Gamma tail-ratio analysis gives `lem:mds-cumulative-hazard-geometry`. Integrating the hazard makes the cumulative hazard strictly geometrically concave and its inverse geometrically convex.
10. `lem:mds-density-ratio-crossing` and an explicit strict log-concavity calculation give `lem:mds-exponential-quantile-ratio`. `lem:mds-quantile-transfer` then gives `prop:mds-gamma-quantile-order` through the inverse cumulative hazard.
11. The strict quantile-ratio order and the two endpoint asymptotics give `thm:mds-pairwise-crossing`. A leading-coefficient tie is resolved strictly in favor of the larger support. A genuine crossing is transverse. No unimodality claim about the ratio of Gamma support densities is needed.
12. The fixed-dimensional exponential-spacing representation and the cumulative-hazard geometry give `thm:mds-log-support-concavity`. Prékopa–Leindler supplies log-concavity; an explicit nonempty open shell of positive probability supplies strictness. No equality classification for the external inequality is used.
13. Strict logarithmic-support concavity gives `lem:mds-adjacent-global-tie`. Strict decrease of the leading coefficients after their largest maximizer, pairwise crossing orientation, and the adjacent-tie lemma order all transition budgets. Together with `thm:gamma-active-uniform`, these give `thm:mds-global-support-staircase` and its complete allocation equality cases. `cor:mds-nonadjacent-crossing-location` locates the remaining pairwise crossings below the optimal envelope.
14. `prop:common-recovery-active-uniform` proves the required general-response properties, then explicitly reuses only the response-independent conditioning and perturbation algebra. It is **not** a dependency of the Gamma proof, so there is no circular argument. The separate support-geometry remark likewise does not assert active-uniformity for arbitrary recovery curves.

The finite rational frozen-pair counterexample rules out an attractive but invalid shortcut. It is not an ingredient of the main theorem.

## Paper II

1. Poisson-tail formulas -> `lem:two-point-radial-collapse`.
2. This lemma and `thm:abstract-two-point-collapse` -> `thm:active-uniform-terminal-cloud`.
3. Strict decrease of x phi'_t(x)/phi_t(x) -> unique efficiency peak rho_t -> unique adjacent support crossings -> strictly ordered beta_q -> `thm:terminal-cloud-staircase` and its corollaries.
4. Fixed-law Poisson splitting and conditional reconstruction independence -> Poisson-binomial identity and dynamic program, including the M = 0 endpoint. Local uniform convergence of bounded Poisson-expectation series gives continuity without a monotonicity hypothesis. Bernstein concentration is an external standard input, not part of the extremizer proof.
5. Monotone-prefix coupling + Poisson Chernoff bounds -> `thm:depoissonization`, with zero reads handled directly before applying positive-mean Chernoff bounds.
6. Coordinatewise monotonicity and conditioning -> calibration/environment guarantees, with 0 < delta, eta < 1 for the product-probability bounds, a measurable finite depth rule, explicit feasibility, and conditional fixed-law sequencing with fresh randomness. The annealed equality case retains a local positive-budget hypothesis.

**No proof dependency crosses between the flagship theorems of Papers I and II.** Bibliographical comparisons do not create such a dependency.

## Deep-audit explication notes

The allocation proof now records the normalized Newton inequality before
ordinary Poisson-binomial log-concavity, and writes the shape-below-one and
shape-one boundary directions explicitly.  The global support proof states
the two inverse-asymptotic rules used at the quantile endpoints and records
that the Pr'ekopa sets are closed convex Borel sets.  Paper II now states
compactness/existence in the abstract collapse proof, proves the threshold-one
efficiency derivative, proves the localization corollary, and explicitly
averages the fixed-uniform transfer inequalities.  These are proof
explications, not new dependency arrows or theorem strengthenings.

## December additions

Paper I uses the one-coordinate pivotal ratio and opposite elasticity derivatives to classify the zero Hessian. Its late-crossing expansion uses the previously proved crossing orientation and uniform log-failure estimates on a growing-budget window. Its first feasible multinomial deadline follows by comparing the first nonzero coefficients of the Poisson mixtures. Paper II uses its pair-collapse argument and the Gamma integral to extend the continuous staircase. The fixed-read mean theorem uses binomial marginals and a separate pair comparison. It requires no independence of the multinomial coordinates.

## Follow-up results

The late multinomial result uses inclusion–exclusion and a strictly convex limiting sum on the zero-sum subspace. The all-budget three-type result uses an independent ordered-simplex coefficient certificate and induction. The high-shape mean comparison uses Gamma moments and the all-must-finish endpoint. The two exact three-type means integrate the second-order-statistic survival function. The proportional-target quantile combines the active-uniform theorem with uniform binomial normal approximation near the minimizing support. The fixed-read expected-count phases use the beta integral and an expansion of its derivative with respect to real support. Only the risk-sensitive counterexample uses the companion paper's frozen-pair certificate.

For exact fixed-read file recovery, conditioning independent Poisson counts yields the multinomial law. Marginal Poisson approximation bounds the difference of the two means uniformly over all laws. The concave envelope, tangent-gap argument and joint conditional normal limit identify the asymptotically optimal decoding probability. The finite concentration corollary invokes the companion's fixed-read mean comparison. The grid certificate uses two-coordinate convexity and mean-preserving rounding. The four-to-six-type phase diagrams use independent polynomial certificates with summation by parts.

The dimension-independent short-budget classification uses the convex decomposition of a sorted law into nested uniform laws. The occupancy transition is affine in the reciprocal of each support size, permitting a finite endpoint certificate for an unbounded catalogue. Equality also requires checking the pure support tuples.

## December 2 research supplement

The [supplementary note](../notes/mds_open_question_resolutions.tex) has its own statement numbering and the following proof dependencies. The exact scope and distinction between analytic proofs and finite certificates are recorded in [OPEN_QUESTION_RESOLUTIONS.md](OPEN_QUESTION_RESOLUTIONS.md).

1. Integer word counting gives `lem:fixed-coprime-no-tie`. Before $(k+1)t$ reads, disjoint recovered $k$-sets give the beta-sum representation in `lem:fixed-initial-beta`. Two direct Prékopa marginal arguments establish geometric log-concavity of the relevant expectation and distribution function. The strictly concave binomial prefactor, the no-tie lemma, and a strict likelihood-ratio comparison give `thm:fixed-initial-support-window`. This proves comparisons among uniform-support candidates without assuming arbitrary-law optimality.
2. Conditioning on the complete counts of all other types gives the two binomial derivative identities in `thm:fixed-four-feasible-global`. The normalized pair derivative is $P-N$, with $P>0$. For the first four feasible budgets, the logarithmic elasticity of $P$ is less than one and that of every nonzero term of $N$ is at least one. Thus $N/P$ strictly decreases and every unequal positive stationary pair is a strict minimum. Compactness and positivity of the optimum give the global every-maximizer statement; no Poissonized optimizer transfer is used.
3. The positive coefficient expansion of the symmetric pair polynomial gives `lem:fixed-pair-polynomial-elasticity`. Together with the conditioning decomposition, the bound on the smallest negative-term index gives `thm:fixed-growing-excess-global`. Its quota condition implies $s<t$, so `thm:fixed-initial-support-window` supplies a unique winning support. The explicit $m=kt+1$ value in `thm:fixed-second-feasible-global` is a corollary of the first-four allocation theorem and the beta first moment.
4. At $t=2,m=2k+2$, subtraction of the $(k+1)$-recovery contribution gives an explicit quadratic correction to the support curve. A polynomial sign certificate for the tail, a shifted positive cubic for $k\ge8$, six exact initial comparisons for $2\le k\le7$, and the no-tie lemma give `thm:fixed-double-two-surplus-support`. The first-four allocation theorem then identifies every globally maximizing law. The positive-curvature calculation in `rem:fixed-natural-interpolation-not-concave` is a separate obstruction; it is not used to prove the discrete result.
5. Paper II's `thm:fixed-cloud` and `thm:fixed-support-phases` are explicitly restated as background in the note. Quantitative logarithmic and exponential remainder bounds give `lem:fixed-count-two-crossing-bracket`. The resulting crossing gap supplies the entire infinite tail; 510 exact rational adjacent comparisons supply the finite range $2\le q\le256$, with $q=1$ handled directly. These, together with the two background theorems, give `thm:fixed-count-two-no-skips`. This dependency concerns expected recovered count and supplies no MDS success optimizer theorem.
6. Strict unimodality of the Gamma marginal risk derivative and a second-variation exclusion of two light coordinates give `thm:risk-two-level`. For $n=t=2$, the exact stationary-point identity, the shape of $C_s(d)$, the boundary-difference identity, and the strictly increasing optimized boundary comparison give every phase and equality case in `thm:risk-two-type-phases`. Root evaluations are illustrations; the classification is analytic.
7. Direct Gamma ratio formulas and a fourth-derivative sign argument give `prop:shape-two-sharp`. Dominated convergence at fixed argument gives the shape-one boundary function; its transformed differential identity and endpoint signs give the unique minimum in `prop:shape-one-boundary`. The latter is an upper bound on the universal sharp lower constant, combined with Paper I's existing $3/5$ bound. The matching universal lower bound is not proved.

The first-budget equality conclusion overlaps Liu–Ma–Zhu's finite-part theorem. The note supplies a direct balanced recovery proof and a general coprime-denominator observation. Its other claims are described as additions relative to the stated repository baseline; no broad literature-priority assertion is inferred from their inclusion here.
