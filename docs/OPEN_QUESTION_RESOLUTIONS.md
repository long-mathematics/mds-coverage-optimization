# December 2 research supplement: scope and proof status

The [research note](../notes/mds_open_question_resolutions.pdf) ([LaTeX source](../notes/mds_open_question_resolutions.tex)) records resolutions and reductions relative to repository commit `b2e84517393ba9a1ab4b0fa91007ecc67a33d02b`. Christopher D. Long remains the sole manuscript author. The note is a supplement to the two active papers; it does not replace their canonical sources or the public v1 deposits. The [open-question ledger](OPEN_QUESTIONS.md) gives the resulting research agenda.

## Mathematical additions and equality scope

### Fixed-read file recovery

For $n\ge k\ge2$, integer quota $t\ge2$, and $m=kt+s$, the pair-conditioning argument proves that every global maximizer is uniform on its positive support whenever

```math
0\le s\le S_t,
\qquad
S_t=\max\left\{3,\left\lfloor\frac{\sqrt{24t+1}-5}{2}\right\rfloor\right\}.
```

All maximizing laws are precisely the uniform permutations on support sizes attaining the finite support maximum. For $s\ge4$, the sufficient quota condition is $t\ge\lceil(s+2)(s+3)/6\rceil$. This is an arbitrary-law statement, proved directly for multinomial counts.

The separate beta-sum theorem compares uniform-support candidates throughout $0\le s<t$. Their support sequence is strictly unimodal, the winner is unique, and larger-to-smaller support ratios strictly increase with the budget. These candidate comparisons give global conclusions only where an allocation theorem also applies. The intersection covers all initial-window budgets for quotas $t=2,3,4$ and the entire new allocation range for $t\ge4$.

An additional polynomial argument proves a unique support winner, hence a unique global optimizer up to permutation, at $t=2,m=2k+2$ for every $k\ge2$. It does not establish new ordering between different budgets. General support uniqueness at $t=2,s=3$ or $t=3,s=3$ remains outside these arguments.

The coprime-support denominator lemma excludes ties between adjacent feasible supports $q,r\ge k$ at **every** feasible integer budget when $k\ge2$. It does not exclude ties between nonadjacent supports having a common factor. The natural real-support interpolation is not geometrically log-concave in general: its logarithmic-support curvature is exactly $226/25>0$ at $k=t=2,m=6,q=2$. This is an obstruction to that interpolation-based proof, not a counterexample to the discrete staircase.

The equality statement at $m=kt$ is also contained in Liu–Ma–Zhu's cited finite-part inducibility theorem. The supplement's direct proof is not claimed as a new literature-priority result.

### Integer expected-count staircase

At quota two, every support $q\ge1$ is uniquely optimal, up to permutation, for the expected number of recovered types at some integer budget, over every finite catalogue containing that support. The proof uses Paper II's allocation and ordered-crossing theorems as background.

The new analytic bound is $\rho q+h-1/4<b_q<\rho q+h+1/4$ for every $q\ge256$, where $\rho$ is the positive root of $e^\rho=1+\rho+\rho^2$ and $h=1+1/(2(\rho-1))$. It gives an integer in each winning interval for $q\ge257$. For $2\le q\le256$, an exact certificate checks the explicit witnesses against both adjacent supports; $q=1$ is handled directly. The unequal ties at three reads do not occur at the strict witnesses. Thresholds $t\ge3$ remain open, and expected-count optimality does not establish MDS success optimality.

### Exponential terminal deficits

For common Gamma shape $\tau>1$, total intensity $M>0$, and risk parameter $\theta>0$, every minimizer has either equal positive coordinates or one light positive coordinate and equal heavier coordinates, with possible zero coordinates. This gives an exact scalar optimization on each support. Shapes $0<\tau\le1$ have a unique full-uniform minimizer.

The two-type, quota-two problem has a complete phase diagram and all boundary equality cases. With $M_0=2.5128624172\ldots$ and $`M_*=8.4020630239\ldots`$, small budgets always choose one active type; intermediate budgets pass directly from equal rates to one active type; budgets above $`M_*`$ have an intervening unequal-positive phase. At its upper transition, the unequal allocation and boundary allocation tie. Exact defining equations and the continuous square-root onset are in the note. Numerical root values illustrate the analytic classification.

### Gamma constants

The shape-two normalized elasticity product has a unique minimum $0.6339916229\ldots$. The shape-one boundary limit has a unique minimum $0.6321461760\ldots$, approached by fixing its minimizing argument and letting the shape decrease to one. These give

$$
\frac35\le C_*\le0.6321461760496851\ldots.
$$

Equality with the upper endpoint is a conjecture, not a theorem. An exact shape-two calculation excludes $2/\pi$ as a universal lower constant. The intermediate-shape mean problem, heterogeneous finite allocations, and sharp high-reliability refinements receive no new general resolution in this supplement.

## Proof review and finite verification

Separate assistant passes independently checked the beta/Prékopa domains and strictness, pair-conditioning identities and coefficient ranges, the expected-count uniform remainder estimates, risk stationary-point and global boundary comparisons, and the double-recovery support sign certificate. These are mathematical assistant audits, not external referee review or proof-assistant certification.

The research-stage checks passed before repository integration. Their exact scopes are:

| Script | Checked scope | Role |
|---|---|---|
| [check_initial_window.py](../scripts/check_initial_window.py) | 9,240 exact beta/word-count comparisons and 7,084 strict adjacent support-ratio comparisons; an additional comparison with the baseline repository occupancy evaluator also passed | Finite diagnostics for the analytic initial-window theorem |
| [check_pair_conditioning.py](../scripts/check_pair_conditioning.py) | 165 symbolic conditional derivative identities and 4,160 integer coefficient inequalities through $D_{128}$ | Diagnostics for the separate analytic all-parameter proof |
| [check_second_feasible.py](../scripts/check_second_feasible.py) | 420 arbitrary-law formula comparisons with an independent occupancy dynamic program, fixed seed 20261202; 19 symbolic slice identities | Formula and algebra verification; not optimization over a sampled simplex |
| [check_two_surplus_support.py](../scripts/check_two_surplus_support.py) | Exact curvature and positivity identities, six initial rational support comparisons, and the $226/25$ obstruction | Exact finite algebra used with the analytic support argument |
| [check_expected_count_threshold_two.py](../scripts/check_expected_count_threshold_two.py) | 510 strict adjacent inequalities for 255 supports, the one-support endpoint, and rational remainder constants | Exact finite component of the no-skip proof; the infinite range is analytic |
| [check_risk_results.py](../scripts/check_risk_results.py) | Symbolic derivative, boundary, and sign identities; high-precision evaluation of exact root characterizations | Supports the analytic phase theorem; decimal evaluations are illustrative |
| [check_gamma_results.py](../scripts/check_gamma_results.py) | Symbolic derivative identities, rational exclusion of $2/\pi$, and high-precision constants and boundary-limit diagnostics | Does not prove the universal sharp-constant conjecture |

The repository integration is checked separately by `make test`, `make pdf`, and `make check`, with the statement registry, PDF manifest, and [visual-review record](VISUAL_REVIEW.md). Build validation and successful finite scripts do not constitute a proof for all parameters. There is no Lean formalization of these results.

## Repository integration validation

The local integration checks completed on December 2, 2026:

| Check | Result |
|---|---|
| `make test` | Passed all existing checks, all seven supplementary scripts, and all 10 regression tests |
| `make pdf` | Built all three PDFs without TeX warnings |
| `make check` | Passed source, references, citations, archive, Markdown links, registry, manifest, and fresh-build PDF text comparisons |
| Statement-registry review | All 64 original statement/context records and both original source hashes are unchanged; the note adds 16 formal statements, including two explicitly recalled background propositions |
| PDF review | All 20 supplement pages inspected in contact sheets, with selected pages also inspected individually; both original sources and PDFs preserved byte-for-byte |

The tracked statement registry now covers 80 formal statements across the two active papers and the supplement. The existing GitHub Actions workflow runs the enlarged test and source/PDF checks for pull requests and updates to `main`.
