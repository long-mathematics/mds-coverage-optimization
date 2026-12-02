# Theorem status

Status after integration of the global Gamma/MDS support results, October 11, 2026. Paper I is now titled **Optimal Allocations for Gamma Completion and MDS Recovery**; its stable source and PDF basenames are unchanged.

| Claim | Location / stable label | Status |
|---|---|---|
| All positive common Gamma shapes; complete equality classification | I, `thm:gamma-active-uniform` | Analytic proof supplied; no Lean certification |
| Integer-shape Poissonized MDS specialization | I, `thm:full-mds-active-uniform` | Corollary of the Gamma theorem, presented with its own statement |
| Mixed Gamma tail-ratio bound | I, `lem:gamma-tail-ratio-bound` | Analytic Riccati proof; finite symbolic identities checked |
| Common-response sufficient criterion | I, `prop:common-recovery-active-uniform` | Analytic proof supplied with all additional slope hypotheses retained |
| Small-budget support and tie-breaking | I, `prop:mds-small-depth` | Proved for fixed finite n, k, and shape greater than one |
| Eventual full support | I, `prop:mds-large-depth` | Proved for k >= 2; not asserted for k = 1 |
| Active-barycenter stability | I, `prop:mds-barycenter-stability` | Facewise result; at the degenerate threshold the new corollary proves a saddle |
| Gamma cumulative-hazard geometry | I, `lem:mds-cumulative-hazard-geometry` | Strict geometric concavity for every real shape > 1; inverse elasticity is positive and strictly increasing |
| Scaled Gamma quantile-ratio order | I, `prop:mds-gamma-quantile-order` | Strict increase for each pair k <= q < r, k >= 2, shape > 1; analytic transfer from exponential order statistics |
| Global MDS pairwise crossings | I, `thm:mds-pairwise-crossing` | Complete dominance-or-unique-crossing classification, including leading-coefficient equality and strict transversality |
| Strict concavity in logarithmic support | I, `thm:mds-log-support-concavity` | Positive real-support interpolation; strictness proved by a positive-measure shell in the Prékopa–Leindler argument |
| Global Gamma/MDS support staircase | I, `thm:mds-global-support-staircase` | Proved for shape > 1 and 2 <= k <= n; consecutive supports q0 through n; no re-entry or skipped transitions after q0; exactly two adjacent supports at each boundary |
| Nonadjacent crossing location | I, `cor:mds-nonadjacent-crossing-location` | Crossing lies strictly between the outer adjacent transition budgets and below the optimum |
| Expected-cloud active-uniform minimizers | II, `thm:active-uniform-terminal-cloud` | Analytic proof supplied for integer t >= 2; t = 1 separately by strict convexity |
| Expected-cloud adjacent-support staircase | II, `thm:terminal-cloud-staircase` | Full analytic phase classification supplied |
| Zero-budget coverage and arbitrary-curve continuity | II, `thm:poissonized-identity`, `thm:dp` | Toolkit includes M = 0; continuity holds for all bounded count recovery curves; monotonicity has its own hypothesis |
| Fixed-read sandwich | II, `thm:depoissonization` | Includes zero reads as a separate case; probability transfer for a fixed law, not optimizer transfer |
| Calibration/environment guarantees | II, `thm:plugin`, `thm:random-environment` | Explicit 0 < delta, eta < 1; measurable finite calibration depth, feasibility, and a conditional fixed-law sequencing model with fresh randomness |
| Annealed one-read bias penalty | II, `thm:annealed-jensen` | Random-probability-vector and positive-budget assumptions stated locally, preserving strict equality classification |
| Late transition budgets | I, `thm:late-crossing` | Expansion through the constant term after scaling by q(q+1), for fixed shape and recovery threshold |
| Degenerate stability threshold | I, `cor:degenerate-saddle` | Classifies the previously unresolved facewise saddle |
| First feasible fixed-read MDS deadline | I, `cor:first-fixed-budget` | Exact value and attaining supports at m = kt; overlaps Liu–Ma–Zhu, Theorem 3.1 |
| Mean defect for real Gamma requirements | II, `cor:real-cloud` | Unique full uniformity through shape one and exact adjacent phases for every shape above one |
| Fixed-read expected coverage | II, `thm:fixed-cloud` | Finite exact comparison and complete equality classification for all m, t, n |
| Late multinomial deadlines | I, `thm:fixed-late` | Eventual uniqueness for unequal quotas, first allocation correction, leading failure constant, and exact eventual uniformity for equal quotas |
| Three-type fixed-read classification | I, `thm:fixed-three` | Complete phase diagram at every budget for two double recoveries among three types |
| Mean completion time | I, `thm:mean-high-shape`, `prop:mean-three`, `prop:mean-three-cubic` | Exactly k positive rates at sufficiently high common shape. The three-type example has distinct exact optima at shapes two and three |
| Proportional recovery target | I, `thm:proportional-quantile` | Optimal Gamma confidence budget through the square-root term with bounded remainder, including the transition to full support |
| Fixed-read expected-count phases | II, `thm:fixed-support-phases`, `prop:fixed-crossing-spacing` | Ordered real crossings, monotone integer winners, second-order crossing location and eventual absence of skipped integer support sizes |
| Risk-sensitive cloud | II, `prop:cloud-risk-asymmetry` | An explicit two-type instance forces every minimizer to be positive and unequal |
| Two double recoveries, up to six types | I, `thm:fixed-six` | Complete classification for every integer budget via homogeneous polynomial certificates and induction |
| Fixed-read decoding in proportional blocks | I, `thm:fixed-recovery-window`, `cor:fixed-reliability` | Optimum over arbitrary sampling laws in the critical window, asymptotically attaining support, confidence quantiles and finite probability bounds |
| Short fixed-read budgets in arbitrary dimension | I, `thm:short-any-size` | All feasible multi-copy, multi-type cases through ten reads, including equality for every finite catalogue size |
| Finite-budget optimization certificates | I, `prop:fixed-grid-certificate` | Explicit quadratic grid error for arbitrary events. Sorted polynomial coefficients can certify exact global maxima for individual recovery instances |
| General intermediate cases | Both | [Current questions and established special cases](docs/OPEN_QUESTIONS.md) |

Here q0 is the largest maximizer of the small-budget coefficient over the available supports. It may exceed k; supports below it are permanently dominated. If q0 = n, there are no transition budgets and full support is optimal for every positive budget. The shape <= 1 and k = 1 classifications are unchanged. The general-response support remark concerns active-uniform candidates; it does not establish an optimizer classification for arbitrary response curves.

All current formal statements are inventoried in [docs/statement_registry.json](docs/statement_registry.json). Schema 2 supplements individual statement hashes with complete source-prefix and whole-source hashes. These conservative fingerprints also detect edits to ambient hypotheses, definitions, and proofs, but are not semantic dependency analysis or mathematical verification. Proof dependencies and suggested audit order are in [docs/PROOF_DEPENDENCIES.md](docs/PROOF_DEPENDENCIES.md).

Prior v30 audit claims are historical context. The integration audit records proof review of the new arguments and localized extraction corrections; it does not claim an external referee report or proof-assistant certification. Finite exact certificates concern only the specified examples and algebraic identities. The new support diagnostics reproduce transition values and selected strict inequalities; numerical diagnostics cannot establish theorem validity for all parameters.

The [localized first-audit repairs](docs/FIRST_AUDIT_CORRECTIONS.md) are retained in full. Relative to that corrected version, the global-support integration preserves every existing formal statement in both papers and adds ten in Paper I.

## Deep-audit clarification baseline

The independent deep audits of Paper I-A, Paper I-B, and Paper II found no
principal theorem, scope, or equality case requiring weakening.  The
subsequent clarity patch makes the mixed Gamma parameters explicit,
expands endpoint inversion and Newton normalization, writes the two
boundary derivatives literally, records the convex/Borel hypotheses in
the Pr'ekopa step, and supplies four omitted proof details in Paper II.
Only `lem:gamma-tail-ratio-bound` changes inside a formal statement
environment, solely to state its existing relation `m = tau - 1`
explicitly.  See [docs/DEEP_AUDIT_CLARIFICATIONS.md](docs/DEEP_AUDIT_CLARIFICATIONS.md).

## Focused Paper II toolkit strengthenings

The concentration theorem `thm:terminal-cloud` now uses the exact integer
failure gaps `n-k+1-Lambda` and `mu-k+1`, including the additional regime in
which the mean lies between the old real-valued threshold and the first
failing lattice point.  The one-read perturbative theorem
`thm:uniform-penalty` now permits `epsilon_i = -1`, so its expansion applies
on the closed simplex, including zero sampling coordinates.  No optimizer,
staircase, or fixed-read classification changes.  See
[docs/PAPER_II_TOOLKIT_STRENGTHENINGS.md](docs/PAPER_II_TOOLKIT_STRENGTHENINGS.md).
