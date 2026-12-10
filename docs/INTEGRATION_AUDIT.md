# Integration audit

Date: October 11, 2026. This records extraction and integration reviews. It does not describe an external referee review, and it is not proof-assistant certification.

## Initial two-paper split

- Checked that the Gamma optimizer statement includes all positive shapes, every-maximizer classification, one-point k = 1 optimum for shape > 1, full-recovery uniqueness, and the shape = 1 / k = 1 constant-objective exception.
- Reviewed the Riccati minimum argument, marginal-ratio cancellation, shadow ordering, two structured perturbations, and boundary-activation arguments while integrating the source. No theorem-strengthening claim was added in the split.
- Preserved the exact small-depth support example, finite-gap limitations, large-depth k >= 2 restriction, and the unclassified degenerate Hessian threshold.
- Shortened the common-response proof only where it duplicates response-independent algebra already proved in the same paper. The proof now names those dependencies and still supplies the general-response derivative signs, peak argument, and final secant inequalities. The dependency direction is acyclic.
- Corrected a normalization slip in the v30 two-point cloud proof: g(x) must equal exp(-x) x^(t-1)/(t-1)! for the displayed derivative h'_S(a) = -g(a)+g(S-a) to be literal. The omitted factor was positive, so the sign and logarithmic-ratio arguments are unchanged. The normalization is now included, and a symbolic regression test checks it.
- Condensed standard coverage calculations without transferring optimizer conclusions to fixed-read, heterogeneous, random-environment, or arbitrary recovery-family settings. Full-count conditional independence and calibration feasibility are explicit.

## Global Gamma/MDS support integration

Paper I is retitled **Optimal Allocations for Gamma Completion and MDS Recovery**. Its source and PDF basenames are unchanged. The new results complete its finite support comparison and belong with its active-uniform theorem; Paper II retains its separate expected-defect objective and independent staircase proof. There are still two active manuscripts. The frozen v30 source is unchanged.

The mathematical additions are:

- Geometric concavity of the Gamma cumulative hazard, derived from the decreasing hazard elasticity already proved in Paper I. The inverse has positive increasing logarithmic elasticity.
- A density-ratio crossing lemma and an explicit exponential-order-statistic comparison, followed by transfer through the inverse cumulative hazard. This proves strict increase of scaled Gamma quantile ratios.
- A complete pairwise support classification from that strict ratio order and the existing fixed-parameter endpoint asymptotics. Leading-coefficient equality yields strict dominance by the larger support for every positive budget; other pairs cross exactly once, transversely, toward the larger support.
- A fixed-dimensional exponential-spacing interpolation of the support curves. Joint convexity and the Prékopa–Leindler inequality give logarithmic-support concavity; a nonempty open shell of positive probability establishes strictness directly.
- An adjacent-tie lemma, strict ordering of all transition budgets, and the complete allocation staircase. The theorem includes the largest-leading-maximizer convention, permanent domination below q0, q0 = n, and exactly two adjacent supports at every transition. Nonadjacent crossings lie below the optimal envelope.

These claims replace the former open questions about global MDS crossings, support re-entry, and skipped transitions. Absence of skipped transitions begins at q0, which may exceed k. No direct unimodality claim about the ratio of Gamma support densities is used. The common-response support observation remains a statement about active-uniform candidates; it does not supply a general allocation theorem.

The proof supplement was checked separately before integration. The integration reuses the existing hazard-elasticity identity and asymptotic results rather than duplicating their proofs. The new supporting external input is Prékopa's 1973 theorem on log-concave measures; the strictness step is proved in the manuscript. The original Gamma allocation proof, all shape-boundary equality cases, and the local Hessian criterion are retained.

A separate analytic review of the integrated text checked crossing direction and transversality, strictness of the support interpolation, the empty-list and leading-tie cases, and the final allocation equality classification. It found no remaining substantive proof defect. Its scope clarifications are incorporated: support-curve formulas extend to all integer q >= k for pairwise comparisons, whereas feasible allocations keep q <= n; endpoint asymptotics for a fixed pair use a finite cap containing that pair; Paper II explicitly restricts its summary of the MDS phase result to k >= 2. The registry diff against the corrected main commit `32a82e03a6ad78331635e465a42c91308eaeafcd` confirms that all 20 existing Paper I statements and all 15 Paper II statements are unchanged, with 10 added statements in Paper I. All 13 Paper II proofs are also preserved byte-for-byte.

## Preserved first-audit corrections

- Paper I writes the complementary response directly as 1 - F_t and specifies the integer threshold in the expected-cloud comparison.
- Paper II's conditional-environment and stochastic calibration guarantees explicitly assume 0 < delta, eta < 1. The calibration rule is measurable and finite, with explicit conditional fixed-law Poisson sequencing generated by fresh randomness; feasibility is retained as a hypothesis.
- Paper II states continuity of the Poissonized success probability for arbitrary count recovery curves taking values in [0,1]. The proof supplies compact-interval series domination. Nondecreasing curves are required separately for monotonicity and bisection; the dynamic-program cost is stated given the recovery probabilities.
- Paper II's coverage toolkit includes M = 0, and its de-Poissonization theorem handles zero reads separately. Its annealed result states the random-probability-vector and positive-budget hypotheses locally. Positive-budget optimizer and strict equality hypotheses are unchanged.
- Registry schema 2 records complete preceding-source fingerprints for each statement and whole-manuscript hashes. The five targeted first-audit regression tests remain in the standard validation workflow.

These corrections were merged separately in [PR #3](https://github.com/long-mathematics/mds-coverage-optimization/pull/3) while the global-support integration was being prepared. The integration retains that corrected version in full. Its disposition and historical validation are in [FIRST_AUDIT_CORRECTIONS.md](FIRST_AUDIT_CORRECTIONS.md). No optimizer is transferred between objectives or from Poissonized to fixed-read sampling.

## Reproducible checks

`make test` runs two exact rational example certificates, exact symbolic identities, deterministic finite Gamma/allocation/staircase diagnostics, and the five first-audit regression tests. The new `scripts/verify_support_phases.py` independently evaluates the support tails, reproduces the transition illustration, and checks selected density, hazard, dominance, and support-concavity consequences at high precision. The script outputs state their scope and tolerances. These computations do not verify all real parameters or certify a global optimum.

`make pdf` and `make check` require standalone compilation, resolved references and citations, no duplicated labels, no uncited bibliography items, matching source/PDF hashes, warning-free TeX logs, and rebuild text agreement. Stable labeled statements are recorded in `docs/statement_registry.json`. Complete source-prefix and whole-manuscript hashes supplement the statement-body hashes, detecting edits to ambient hypotheses, definitions, notation, and proofs. These conservative fingerprints are not semantic dependency analysis. The validator also checks local links in the audit documentation and all tracked READMEs.

The exact archive hash is checked separately. Visual review of the generated pages is recorded in `docs/VISUAL_REVIEW.md`. CI verifies text/layout warnings but does not replace visual or mathematical review.

The completed local validation is recorded in [global_support_validation.json](global_support_validation.json): all three standard commands and the five first-audit regression tests passed, both PDFs rebuilt without warnings (27 pages in Paper I and 14 in Paper II), all 45 formal statements were inventoried, and fresh outputs matched all four recorded diagnostic files. The earlier `initial_validation.json` remains the historical record of the initial split.

## Still required for stronger certification

The dependency ledger supports further independent review paper by paper. No Lean theorem is yet formalized. Future formalization must include boundary cases, hypotheses and equality-case correspondence, and transitive-axiom checks rather than merely a successful build.

## Deep audits and clarity-only integration

Separate deep audits reconstructed Paper I-A (Gamma allocation), Paper I-B
(global support phases), and Paper II.  They found no fatal gap, no principal
statement requiring weakening, and no missing equality case.  The resulting
patch adds only the explicit intermediate steps listed in
[DEEP_AUDIT_CLARIFICATIONS.md](DEEP_AUDIT_CLARIFICATIONS.md).  Optional
strengthenings of the Paper II concentration and perturbation statements
were deliberately not introduced.  The frozen v30 source remains unchanged.

## Focused Paper II toolkit strengthening

A later focused change adopts the two optional strengthenings identified by
the Paper II deep audit.  The Bernstein bounds use the exact first failing
integer thresholds, and the one-read perturbative expansion permits boundary
sampling laws.  The simple sufficient Bernstein margin is retained; the
exact quadratic inversion is deliberately not added.  No Paper I source or
principal Paper II optimizer/staircase result is changed.

## December 1, 2026 submission audit

The [audit and open-problem record](DECEMBER_AUDIT.md) covers five added results, recent literature, the finite verification, and the submission assessment for each active paper.

## Follow-up research after the public v1 editions

The [follow-up record](OPEN_QUESTIONS.md) identifies fourteen added statements and the unresolved cases. Existing formal statement bodies match the v1 registry. The proof review checked global localization before using a local Hessian at late fixed deadlines, the cost of moving mass to extra types in the high-shape mean comparison, and the normal quantile inversion at the proportional-target boundary. Both three-type results use exact polynomial coefficients on the entire sorted simplex. The deadline induction uses three nonnegative partial sums and summation by parts. The fixed-read expected-count proof treats real budget crossings before restricting to integers. The risk counterexample transfers the published frozen-pair certificate by an exact product identity.

The fixed-read block analysis was checked separately from the Gamma quantile. A uniform bound of one on the mean-count Poissonization error holds for all sampling laws. A tangent-line deficit confines every competitive rate profile at the proportional target, including at the support cap. The conditional characteristic-function bound uses the positive fraction of rates bounded away from zero and the two counts zero and one with the same recovery indicator. The projected covariance accounts for the deterministic total. Only fixed confidence uses the normal quantile. The vanishing-error result uses the finite concentration bounds. For the small exact phase diagrams the base checks include the all-distinct correction, an ordered-simplex equality test, and polynomial induction for all subsequent budgets. The finite calculator was compared to direct enumeration of ordered read strings.

## December 2, 2026 open-question research supplement

The [supplementary proof note](../notes/mds_open_question_resolutions.pdf) ([source](../notes/mds_open_question_resolutions.tex)) records the research developed against baseline `b2e84517393b`. The two canonical paper sources retain their existing statements. The supplement is identified separately in the theorem-status and dependency ledgers, and the [focused scope record](OPEN_QUESTION_RESOLUTIONS.md) distinguishes its conclusions from the questions still open.

The proof review checked the following scope-sensitive points:

- The fixed-read allocation proof conditions on multinomial counts directly. It excludes unequal positive pairs from **every** global maximizer for the stated surplus range; it does not infer arbitrary-law optimality from Poissonization or from candidate-support comparisons.
- The beta representation and its two Prékopa applications apply to $kt\le m<(k+1)t$. The covariance comparison is strict because its density ratio changes from $(r/q)^{kt}$ near zero to one at the upper endpoint. The global no-coprime-tie lemma supplies support uniqueness once unimodality is proved.
- The first-four-budgets allocation theorem does not need the initial-window restriction. Support uniqueness beyond that window requires a separate argument. The added $t=2,m=2k+2$ polynomial argument supplies one such case; no general uniqueness or inter-budget ordering is claimed at $t=2,s=3$ or $t=3,s=3$.
- The general surplus condition follows from a coefficientwise pair-polynomial elasticity bound. The coefficient of the largest positive pair polynomial is positive even at a support-$`k`$ maximizer. If the negative part vanishes, the slice is strictly increasing; otherwise the logarithmic-derivative comparison rules out an unequal positive maximum.
- The expected-count theorem proves the infinite support range analytically and uses exact rational arithmetic for the finite remainder. The exceptional unequal ties at three reads do not enter the strict quota-two witnesses. This closes only the expected-count question at threshold two.
- The risk structure theorem allows at most one light positive coordinate. The two-type classification includes both transition ties, the direct equal-to-boundary regime, and the exact condition for a nonempty unequal-positive phase. The envelope derivative proves a unique global boundary crossing.
- The Gamma shape-one limit is an upper bound on the optimal universal lower constant. The matching lower bound remains a conjecture. Exact shape-two and boundary-limit minima do not close the universal question.

The initial-budget equality case already belongs to the cited Liu–Ma–Zhu theorem; the note supplies a direct proof in recovery notation. Its background expected-count allocation and ordered-crossing statements are identified as results from Paper II. The exact failure of geometric log-concavity for the natural $k=t=2,m=6$ interpolation is recorded as a proof obstruction, not as a counterexample to the integer staircase.

Separate assistant passes performed the mathematical reviews; this record does not claim an external referee report. The seven research-stage scripts passed with the scopes and counts listed in [OPEN_QUESTION_RESOLUTIONS.md](OPEN_QUESTION_RESOLUTIONS.md). Repository build checks, registry/source correspondence, PDF hashes, and visual inspection are distinct integration checks. No Lean or other proof-assistant coverage is claimed.
