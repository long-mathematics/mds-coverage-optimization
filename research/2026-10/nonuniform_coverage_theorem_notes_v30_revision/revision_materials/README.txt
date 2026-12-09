VERSION 30 REVISION PACKAGE
Active-Uniform Laws for Coverage and Gamma Completion
Christopher D. Long
October 11, 2026

MAIN FILES

nonuniform_coverage_theorem_notes_v30.tex
    Complete, standalone LaTeX manuscript. The bibliography is inline, and
    there are no external input files or figure dependencies.

nonuniform_coverage_theorem_notes_v30.pdf
    Compiled 69-page manuscript, with hyperlinks and a dedicated contents page.

revision_materials/v29_to_v30.diff
    Unified source diff against the attached v29 used as the revision baseline.

revision_materials/baseline/nonuniform_coverage_theorem_notes_v29.tex
    Exact baseline source, retained to make the comparison reproducible.

revision_materials/v30_validation.json
    Source hashes, label/citation checks, retained-section comparisons,
    theorem/page map, PDF geometry results, and review scope.

revision_materials/checks/
    Reproducibility scripts, results, and dependency list, described below.

SHA256SUMS.txt
    SHA-256 checksums of all other files in this archive.

SUBSTANTIVE CHANGES

1. Gamma completion theorem and equality cases (Section 5, pp. 23-33)

   Theorem 10, on p. 24, now proves the deadline allocation theorem for every
   positive common Gamma shape tau. At fixed total intensity M, the maximum
   probability of at least k recoveries equals the maximum over support
   sizes q=k,...,n of the binomial tail with success parameter F_tau(M/q).

   For tau>1, every maximizing allocation is uniform on its positive support.
   For 0<tau<1, the unique maximizing vector is full uniformity. At tau=1,
   full uniformity is uniquely optimal for k>=2; for k=1, every allocation
   has the same success probability. The endpoint support classifications
   are also stated explicitly. Theorem 11 preserves the original
   Poissonized MDS theorem as the integer-shape specialization.

   The proof has been rewritten around the Gamma integral ratios P and Q,
   a real-parameter Riccati argument, pivotal-probability shadow equations,
   and a direct feasible second variation. Lemma 2 proves

       3m/5 < eta(z) zeta(z) < m,  m=tau-1>0.

   The two resulting slope monotonicities exclude the final one-small
   asymmetric pattern. The proof covers real shapes directly; it does not
   infer a continuum theorem from integer checks or numerical interpolation.

2. Support selection and local stability (Section 6, pp. 33-38)

   Added the small-budget binomial-tail expansion, the leading coefficient
   optimization, exact tie-breaking toward the larger support, and a
   continuous localization reducing the leading support search to adjacent
   integers. The example k=10, tau=2 has small-budget optimal support q=12
   whenever n>=12; its comparisons are rationally certified.

   Added the large-budget failure asymptotic and eventual unique full
   support for k>=2, along with the exact constrained Hessian at an active
   barycenter and its unique stability threshold when such a threshold
   exists. The zero-Hessian case is explicitly left unclassified by that test.

   Added a realizable frozen-pair counterexample showing why arbitrary
   pairwise equalization or collapse is not a substitute for the full
   stationary-point argument. Both strict gaps have exact rational
   certificates, not just decimal evaluations.

3. Completion races and completed rate mass (Section 7, pp. 38-42)

   Theorem 13 orders the total assigned rate of the first C completed labels
   in increasing-convex order along rays from the uniform rate vector.
   The result holds for exchangeable, almost surely finite positive
   requirements with atomless pairwise ratios. Independence is not needed
   for this rank-mass theorem. Gamma requirements satisfy its hypotheses
   for every positive shape, and the iid full-density condition yields
   strict comparison in every nonzero radial direction.

   The proof handles simultaneous crossings, the domain condition in the
   scaling argument, and a zero-rate endpoint. The endpoint extension also
   handles the possible upward jump at 1 of a finite increasing convex cost.

   The exponential specialization explains the LRU cache-set law,
   residual-mass transforms, and conditional exponential/geometric
   discovery increments. These identities are explicitly separated from
   the fixed-deadline MDS objective and from non-exponential residual-age
   dynamics. Marginal increment orders are not claimed to order their
   dependent sum.

4. A common-response criterion (Section 8.1, pp. 47-50)

   Proposition 9 abstracts the active-uniform argument to a common
   absolutely continuous recovery response. It states the density endpoint,
   smoothness, strict log-concavity, and two tail-ratio slope conditions
   explicitly and supplies a complete proof. General recovery-family
   probability identities are distinguished from optimizer classification.

5. Perturbations and model assumptions (Sections 2-3, 8-10)

   Proposition 10 gives an event-probability perturbation bound by common
   uniform coupling, including the Gamma density Lipschitz constant for
   tau>=1. The accompanying support-gap statement concerns finitely many
   perturbed candidates; it does not assert a positive gap from all nearby
   nonuniform allocations.

   The Poissonized and general recovery-curve identities now explicitly
   condition each strand's success probability on the entire count vector,
   while requiring dependence on that strand's own count and conditional
   independence. The dynamic-program bisection statement now requires a
   feasible target bracket. A random-environment remark distinguishes a
   fixed allocation from an environment-dependent decision.

6. Organization, notation, and references

   Rewrote the title, abstract, introduction, related work, and further
   directions to reflect the proved Gamma extension and clock connection.
   Retained integer t for count thresholds and used tau for continuous
   Gamma shape. Renamed the expected-cloud efficiency function to a_t so
   g_tau consistently denotes the Gamma density.

   Grouped recovery-family and common-response material with the coverage
   theory. The motif posterior, radial orbit, orbit certificate, and
   likelihood/decoding sections now appear consecutively; each of their
   source bodies is unchanged from v29. The bibliography has 24 cited
   entries, including the relevant recent coupon-collection papers,
   Gamma-function literature, and the nonuniform-permutations repository.

WHAT REMAINS OPEN

The exact expected-cloud staircase remains a proved result. A comparable
global MDS support-phase theorem is not claimed: uniqueness of crossings,
reappearance of previously optimal supports, and skipped support sizes
remain questions. Exact fixed-read optimization for thresholds t>=2,
heterogeneous curves or costs, weaker common-response criteria, and joint
clock/stopping-time comparisons also remain open in the draft. The
first-copy fixed-read case is attributed to the existing literature.

BUILD

From the archive's top-level directory, run:

    latexmk -pdf -interaction=nonstopmode -halt-on-error \
        nonuniform_coverage_theorem_notes_v30.tex

Alternatively, run pdflatex repeatedly until references stabilize.
The source uses standard TeX packages: fontenc, lmodern, microtype,
geometry, amsmath, amssymb, amsthm, mathtools, enumitem, and hyperref.
The delivered PDF was compiled with pdfTeX 1.40.25 / TeX Live 2023.

VERIFICATION AND REPRODUCIBILITY

The Gamma proof, support statements, common-response criterion, clock
theorem, and model clarifications received independent mathematical
reviews. No required mathematical corrections remained after integration.
This is a detailed mathematical audit, not a proof-assistant certification.

The final build has no LaTeX warnings, overfull/underfull boxes, duplicate
labels, undefined references, unresolved citations, or unused bibliography
entries. All 69 pages were rendered and reviewed in contact sheets, with
full-resolution inspection of the front matter and selected theorem,
proof, counterexample, criterion, perturbation, and bibliography pages.
Text geometry checks found no text outside the page boundaries.

The existing checks/mds_gamma_verify.py and its recorded results are
carried forward unchanged from the completed audit. They check symbolic
Riccati identities, the former integer coefficient calculation, a real
Gamma grid, seeded allocation samples, and an exact frozen-pair certificate.
Their dependency list is checks/requirements.txt. To reproduce them:

    python3 revision_materials/checks/mds_gamma_verify.py

The new v30 certificates use the same rational bounds displayed in this
manuscript and were executed for this revision. They require only the
Python standard library:

    python3 revision_materials/checks/v30_exact_certificates.py

Both recorded result files report all checks passed. Finite computations
support consistency and certify the explicit examples; the analytic
proofs establish the statements on continuous parameter ranges.

BASELINE

The revision starts from the attached v29 source with SHA-256:

53cd9bb78e25f19359d11009dd7a4ab3563e6bfac8354ea4753da5ebc5f7f1a3

The complete baseline and unified diff are included. No submission or
repository publication is part of this revision package.
