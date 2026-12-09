# First audit of the two MDS coverage papers against v30

**Audit date:** October 11, 2026.  
**Repository snapshot:** `long-mathematics/mds-coverage-optimization`, commit `d5a8b96201785a02fb93b0cc93ba6a658c55345a`.  
**Status:** First-pass source-preservation, mathematical-dependency, equality-case, asymptotic-scope, and formalization-readiness audit. Not proof-assistant certification, a completed deep referee audit, or a new novelty/literature audit.  
**Changes:** No remote repository writes and no manuscript changes. Proposed corrections below have not been applied.

## 1. Executive finding

The principal results survived the extraction. I found no gap in either principal proof on this pass. Paper I preserves the complete positive-shape Gamma optimizer theorem; Paper II preserves the complete expected-cloud optimizer and staircase theorems, including support ties. No indispensable intermediate lemma of these proofs was lost.

The manuscripts are not completely clean as printed. Paper II's random-environment statement lost an explicit restriction on its error parameters. The calibration theorem also needs that domain stated locally. Paper I uses one undefined symbol in a comparison remark. Two minor reductions in the wording of the probability toolkit should also be acknowledged rather than described as literal preservation of every v30 statement.

These are localized repairs. None calls for weakening a principal extremal theorem, restoring the old integer coefficient/root-curve argument, or recombining the two papers.

## 2. Provenance and what was actually compared

The local manuscript and archive bytes were matched to the Git blob identities returned by GitHub for the pinned current commit. The frozen v30 is also byte-for-byte equal to the original v30 attachment. The two README-only changes after the initial repository package were reconstructed in a private working copy and their Git blob identities matched to the current commit before running validation. No paper source was reconstructed or edited.

| Source | Bytes | SHA-256 |
|---|---:|---|
| Paper I | 57,218 | `36854a9c5a0890462e78f601f9873342e58a31209ffb62ea8b927bba73c2e990` |
| Paper II | 33,721 | `a44203e4a1b3c2a21e9b8c68637af23eba65dfa7656520e7cd1b79f192485980` |
| Frozen v30 | 165,086 | `b02adfe4de5352b20edc27420692f272f06e5503180e506eb9538ca680e3eda3` |

There are 20 labeled theorem/lemma/proposition/corollary statements in Paper I. **All 20 match their v30 statement environments byte-for-byte.** The complete main Gamma section differs from v30 only in three contextual sentences: introductory framing and replacements of internal cloud references by citations to the companion. Its mathematical proof is unchanged.

Paper II has 15 labeled statements. Five statement environments are byte-for-byte identical, two corollaries preserve their statements with stable labels added, seven toolkit statements are condensed, and one monotone-transfer corollary consolidates earlier material. The detailed correspondence is recorded in Section 10 and `statement_comparison.json`.

**Correction to the earlier explanation of the page-count reduction:** the shorter Gamma proof was already in v30. It was not newly substituted during the 69-to-34-page extraction. The extraction mainly removed other research programs, duplicated exposition, and routine calculations. This is reassuring for preservation of the central proof, but does not by itself certify that proof.

## 3. Required and recommended local corrections

### A1. Restore error-parameter domains in Paper II

**Locations:** Proposition 7.2, source lines 725–743; Theorem 7.4, lines 770–794.  
**Severity:** Required hypothesis clarification; the unrestricted formulation is false.  
**Provenance:** v30 explicitly included `0 < delta, eta < 1` in the random-environment theorem (line 3026). The extracted proposition omits it. The calibration theorem did not state these ranges locally in v30 either; its local underspecification is inherited rather than a newly lost explicit hypothesis.

The implication being used is

```math
\mathbb{P}(q\ge 1-\delta)\ge 1-\eta
\quad\Longrightarrow\quad
\mathbb{E}q\ge(1-\eta)(1-\delta),
\qquad 0\le q\le1.
```

It is valid with the intended error-probability restrictions, but not for unrestricted real parameters. For an exact counterexample, take one type with threshold one, deterministic sampling probability one, and budget `M = log(2)`. Its success probability is `1/2`. Set `delta = eta = 2`. The premise is true, but the claimed lower bound is one. The same example with deterministic calibration lower bound one satisfies the unrestricted calibration premises and contradicts their conclusion.

**Proposed edit:** explicitly begin both probability guarantees with `Let 0 < delta, eta < 1`. Alternatively the purely probabilistic product bound works on the closed unit square, but the open interval reproduces the earlier convention and is compatible with the logarithmic concentration bounds. This is not a counterexample to the intended theorem.

### A2. Define the missing tail symbol in Paper I

**Location:** comparison remark after Theorem 2.15, source line 659.  
**Severity:** Missing local notation, not a proof gap.  
**Provenance:** the v30 model defined the Poisson lower tail; that model section is no longer in Paper I.

The remark contains `(n-q)+q psi_t(M/q)`, but `psi_t` has no definition anywhere in Paper I. Define

```math
\psi_t(x)=1-F_t(x)=e^{-x}\sum_{j=0}^{t-1}\frac{x^j}{j!},
\qquad t\in\{1,2,\ldots\},
```

or replace the occurrence by `1-F_t(M/q)`. Neither the principal theorem nor its proof uses this undeclared symbol.

### A3. Restore the unconditional continuity clause

**Location:** Paper II, Proposition 5.2, lines 515–534; compare v30 lines 392–417.  
**Severity:** Minor loss of stated scope, not an incorrect assertion.

In v30, continuity is asserted for all bounded recovery curves `s_i : N -> [0,1]`; monotonicity requires nondecreasing curves. The condensed wording places both continuity and monotonicity under the monotonicity assumption. The series proof still establishes the stronger original continuity claim.

**Proposed wording:** “For arbitrary recovery curves taking values in `[0,1]`, the success probability is continuous in `M`. If every curve is nondecreasing, it is also nondecreasing. Bisection requires a feasible target bracket.”

The arithmetic complexity `O(nk)` concerns the tail recurrence given the recovery probabilities; it does not include exact evaluation of arbitrary infinite-series recovery expectations.

### A4. Account explicitly for zero-budget toolkit cases

**Locations:** Paper II's model fixes `M > 0`; Proposition 5.1 inherits it. Theorem 6.1 explicitly assumes `m >= 1`. The v30 coverage identity allowed `M >= 0`, and its fixed-read theorem used `m in N`.

The principal optimizer theorems correctly retain positive budget, which is important for their equality classifications. The supporting probability identities also make sense at zero budget. The fixed-read inequalities at `m = 0` are trivial, while the displayed Chernoff proof uses `log(m/lambda)` and therefore should stay in the positive case.

**Proposed treatment:** add a sentence extending only the toolkit identities to `M = 0`, with Bernoulli parameters `s_i(0)`, and handle the zero-read sandwich directly. Do not silently extend the normalized sampling-law optimizer uniqueness statements to zero budget. This is a harmless endpoint omission, not a defect in the positive-budget theorems.

### A5. Record ambient hypotheses before formalization

This is a prospective audit-infrastructure improvement, not a missing hypothesis in the current central proof. Some conditions occur outside individual theorem environments: for example, the asymmetric-pattern subsection fixes `tau > 1` and `2 <= k <= q-1`, and the asymptotic section fixes `n,k,tau`.

The statement registry hashes only theorem/lemma/proposition/corollary environments. It does not fingerprint these surrounding declarations or definitions. Therefore a future header change could change the mathematical meaning without altering a registered statement hash.

For formalization, record the full ambient context per statement, or restate its essential assumptions explicitly. In Paper II, restate that `P` is a random probability vector in Proposition 7.3 rather than relying on notation introduced in Proposition 7.2. Make integer index domains, positive budgets, independence, and measurable finite-valued depth-selection rules explicit where they enter probability statements.

## 4. Paper I: principal theorem and equality audit

Theorem 2.1 retains `n >= 1`, `1 <= k <= n`, every common Gamma shape `tau > 0`, and every budget `M > 0`, with independent recovery indicators and an unweighted sum constraint.

| Regime | Equality/optimizer conclusion checked |
|---|---|
| `tau > 1` | Every maximizer is uniform on its positive support; the maximizing supports are exactly the maximizers of the finite binomial-tail comparison. |
| `0 < tau < 1` | Full uniformity is the unique maximizing allocation. |
| `tau = 1`, `k >= 2` | Full uniformity is the unique maximizing allocation. |
| `tau = 1`, `k = 1` | Every allocation ties at `1-exp(-M)`. |
| `tau > 1`, `k = 1` | Exactly one positive coordinate; any choice of that coordinate is optimal. |
| `k = n` | Full uniformity is unique for every positive shape. |

The singleton case `n=k=1` is consistent with all overlapping statements. No differentiability at a zero allocation is assumed for shapes below one. For shape greater than one, stationarity is applied only in the relative interior of the maximizer's positive support. Supports of size below `k` are excluded by their zero success probability and the positive value at a feasible `k`-point allocation.

Theorem 2.2 is an actual integer-shape specialization, not an inference from numerical agreement. Theorem 2.15 is a dimensional specialization and does not create a circular proof dependency.

### 4.1 The shorter proof: analytic checks

With `m=tau-1`, the tail-to-density identities are

```math
P(z)=\int_0^\infty e^{-u}(1+u/z)^m\,du,
\qquad Q(z)=z\int_0^1e^{zv}(1-v)^m\,dv.
```

For fixed `m > -1` they are valid and locally differentiable under the integral. For `m > 0`, their derivative signs give `P'<0`, `P''>0`, `Q'>0`, `Q''>0`. A compact neighborhood of a positive `z` supplies integrable exponential/polynomial domination; the `(1-v)^m` endpoint is integrable precisely because `m > -1`.

I re-derived the two Riccati equations and the critical-point identity for `W=eta zeta` by differentiating the full `(W,Delta)` vector field before imposing `W'=0`. In particular, no identity valid only at critical points was differentiated as though it held in a neighborhood. The result is

```math
\frac{z^2W''}{2W}
=z-\left(\frac{m^2}{W}-W\right)
-\frac{m-W}{m+W}(z-m+1)^2.
```

At a critical point with `W <= 3m/5`, this is bounded above by

```math
-\frac{(z-m-1)^2}{4}-\frac m{15}<0.
```

Because `W -> m` at both ends, a violation of the claimed lower bound would force an interior minimum contradicting this calculation. The upper bound `W<m` follows independently from the tilted-integral covariance identities giving `eta'<0` and `zeta'>0`. The proof is valid for all real `m>0`; no finite integer coefficient argument is being imported.

For a formalization-friendly endpoint lemma, one can avoid any temptation to differentiate an unspecified asymptotic remainder. The exact identity

```math
z\eta(z)
=m\frac{\int_0^\infty e^{-u}u(1+u/z)^{m-1}\,du}
        {\int_0^\infty e^{-u}(1+u/z)^m\,du}
\longrightarrow m
```

follows directly by dominated convergence as `z -> infinity`. The other endpoint limits follow from the exact tail ODEs and the first integral asymptotics. This supplements the justification already compressed in Lemma 2.4; it is not a replacement for a false claim.

The logarithmic derivative calculation

```math
z(\log L_2)'=(\eta+\zeta)\left(2-\frac m{\eta\zeta}\right)>0
```

correctly turns the lower bound into the second slope monotonicity. The strict decrease of `L_1` follows from the derivative signs.

### 4.2 Bernoulli shadows and asymmetric patterns

The pivotal derivative is `g(lambda_i) Pr(sum_{j != i} B_j = k-1)`. Pair conditioning uses the positive masses at `k-1` and `k-2` of the remaining sum and gives a parameter `alpha<1`, without assuming `alpha>=0`. Positivity is checked on the positive face, including the endpoint indices of the shadow sum.

The cancellation `N_alpha'=u'(1-alpha F)` proves the required unique marginal peak and its strict motion with `alpha`. Bernoulli-convolution log-concavity gives the correct ordering of shadow parameters. These two facts exclude three distinct active levels. Splitting two equal small coordinates gives a strictly positive second derivative, leaving only the one-small configuration.

For that configuration the binomial coefficient calculation really is

```math
\frac{D_y}{D_x}
=a\frac{P(x)}{P(y)}+b\frac{Q(x)}{Q(y)},
\qquad a=\frac{q-k}{q-1},\quad b=\frac{k-1}{q-1}.
```

The two Cauchy mean-value comparisons yield `K_x<0<K_y` at stationarity. Along the fixed-sum path `y=(M-x)/(q-1)`, the chain rule gives

```math
G'=D_x-D_y=-D_xK,
\qquad G''=-D_x\left(K_x-\frac{K_y}{q-1}\right)>0.
```

The factor from the `q-1` equal large coordinates is correctly accounted for. No existence or monotonicity of a one-small root curve is needed. This excludes a local maximum in the full face, because an interior full-face local maximum must also be a local maximum along every feasible smooth path.

### 4.3 Shape boundaries and endpoints

For `tau>1, k=1`, strictly increasing hazard makes merging two positive coordinates strictly improve success. For `k=q`, `Q'>0` makes `log F` strictly concave for every positive shape, giving the full equality case without invoking log-concavity of a Gamma density when the shape is below one.

For `0<tau<1`, marginal ratios are decreasing, so a maximizing positive face is uniform. Activating a zero coordinate gains a positive multiple of `epsilon^tau`, whereas the loss at a fixed positive donor is `O(epsilon)`. The donor stays away from zero. This is a pointwise boundary exclusion, not a uniform estimate over all boundary faces, and pointwise exclusion is sufficient.

For `tau=1, k>=2`, at a uniform `q`-point face the activation/donor derivative ratio is `q/(q-k+1)>1`. The case `q=k` is included. For `k=1`, the proof separately uses the constant objective rather than this strict inequality.

### 4.4 General-response and perturbation results

Proposition 4.1 retains every v30 density and slope hypothesis. Its shorter proof explicitly reuses response-independent conditioning and perturbation arguments, while reproving the density-specific endpoint and marginal properties. There is no dependency from the Gamma proof back to this proposition. In a Lean implementation the reused arguments should be stated as generic lemmas; applying specialized Gamma theorem statements directly to a general response would not be justified merely by matching notation.

The perturbation estimate remains an event-probability coupling bound, not a positive gap from every nonuniform allocation. Its finite-comparison remark correctly distinguishes these claims and excludes a global Lipschitz constant at shapes below one.

## 5. Asymptotic scope audit

The beginning of Paper I's support section explicitly states that `n,k,tau` are fixed throughout its asymptotic assertions. This is sufficient for the comparisons actually made.

### Small budget

For `tau>1`, Proposition 3.1 correctly gives

```math
V_q(M)=\frac{\binom qk}{\Gamma(\tau+1)^kq^{\tau k}}M^{\tau k}
\left[1-\frac{\tau k}{(\tau+1)q}M
+O\!\left(M^{\min\{2,\tau\}}\right)\right].
```

The remainder is uniform over the fixed finite set of supports. The Gamma expansion contributes relative error `O(M^2)` and the remaining binomial terms contribute `O(M^tau)`. Since `min(2,tau)>1`, neither interferes with the first-order tie-breaking term. A tie in the leading coefficient is therefore resolved by the larger support, as stated.

The continuous localization uses the strictly decreasing logarithmic derivative of `binom(x,k)/x^(tau k)`, and the harmonic-number endpoint test has the correct threshold. The exact `k=10,tau=2,q=12` certificate still agrees with the theorem.

Do not silently allow `tau=tau(M)` to tend to one in the tie-breaking argument. For example, `tau(M)=1+1/log(1/M)` makes `M^(tau(M)-1)=exp(-1)`, not a quantity tending to zero. Nor does the proof assert a uniform support cutoff across parameters approaching a leading-coefficient tie. This is a boundary of the current theorem, not a missing qualifier in it.

### Large budget

Proposition 3.4 correctly uses the upper Gamma asymptotic at a fixed shape and a binomial failure tail. With `r=q-k+1`,

```math
1-V_q(M)\sim\binom q{k-1}
\frac{(M/q)^{(\tau-1)r}}{\Gamma(\tau)^r}e^{-rM/q}.
```

The standard incomplete-Gamma expansion used here is expressly a fixed-shape expansion; DLMF Section 8.11(i) provides an external cross-check. When `k>=2`, the failure decay rate `1-(k-1)/q` increases strictly with `q`. Finitely many supports then yield eventual full support. The conclusion is not claimed for `k=1`, and the exceptional cases are treated explicitly.

The eventual cutoffs depend on the fixed parameters. No growing-`n`, growing-`k`, or uniform-in-shape cutoff is supplied.

### Stability and bias

Proposition 3.5 is an exact constrained-Hessian formula. Its sign criterion and unique positive threshold are correct. At the threshold the Hessian vanishes, and the paper explicitly refrains from classifying the point. Facewise local maximality is not asserted to imply global maximality.

Paper II's one-read bias and annealed bias formulas have explicit finite remainder bounds. They require no unstated limiting regime. Interpreting their quadratic term as a dominant asymptotic correction in a changing-parameter regime would, however, require checking that the displayed remainder is smaller.

## 6. Paper II: principal proof and equality audit

Theorem 2.1 retains all global minimizers, not just existence of a symmetric minimizer. The abstract two-point-collapse theorem is present, and its application replaces only a duplicated proof. A global minimizer exists by compactness; any unequal positive pair admits a strict improvement, forcing equal positive coordinates.

The Poisson two-point calculation is sound. The logarithmic density ratio is strictly concave on the half-interval, and its sign pattern makes an asymmetric critical point a maximum rather than a minimum of the pair objective. The density normalization missing from one displayed v30 derivative was corrected in the extracted paper; it is a harmless positive factor for the sign proof, but the current displayed derivative is now literally correct.

The staircase proof retains the essential stronger property: strict decrease of the elasticity `x phi'_t(x)/phi_t(x)`. Unimodality alone would not justify all the crossing conclusions. Here it implies that `log a_t(x)-log a_t(cx)` decreases strictly for `0<c<1`. The zero lies between `rho_t` and `rho_t/c`, giving

```math
q\rho_t<\beta_q<(q+1)\rho_t<\beta_{q+1}.
```

These inequalities order adjacent crossings. The adjacent comparison signs then prove the global staircase, rather than merely a local comparison.

The equality classification is preserved precisely:

* For threshold one, full uniformity is the unique sampling-law minimizer at positive budget.
* For higher thresholds away from a crossing, the support **size** is unique, but any subset of that size can be active.
* At `M=beta_q`, exactly sizes `q` and `q+1` tie. The minimizing allocations are the union of their active-uniform permutation families, not arbitrary mixtures of tied allocations.

The clipping corollary and full-support threshold follow from the ordered crossings. The case `n=1` is handled separately as trivial. No MDS-success theorem or Gamma-tail inequality is a dependency of this staircase argument.

## 7. Probability toolkit and intentionally excluded material

The full-count conditional-independence assumption survives the extraction and is strong enough to factor the unconditional recovery law. The dynamic program, Bernstein inequalities, monotone-prefix coupling, and conservative lower-bound coupling are correct at their intended parameter ranges. The fixed-read transfer still evaluates a specified sampling law; it does not identify exact multinomial optimizers.

The random-environment formulation in terms of the random probability vector is adequate in the stated hard-threshold model. In the earlier model the conditional count law depends on the environment only through that vector; conditioning down to the vector does not change the product-Poisson kernel.

The annealed and calibration arguments should have their probability-vector, error-range, and measurability hypotheses explicitly available to each eventual formal statement. Lower calibration bounds are correctly not renormalized, and the feasibility condition remains explicit.

The completed-rate-mass results, general reliability-polynomial/inclusion-exclusion formulas, and motif-channel posterior/capacity/decoding results are deliberately not active-paper theorems. Their source is preserved in v30, and they are not dependencies of the retained extremal proofs. Some consequences of the older toolkit are now combined into one proposition or follow immediately rather than carrying their old separate labels; absence of those labels is not loss of a proof ingredient.

## 8. Self-containment and formalization readiness

At the ordinary research-paper level, both principal arguments are independently self-contained up to standard mathematical tools. The common-response proof in Paper I reuses only lemmas inside Paper I. References to the companion papers are contextual, not theorem hypotheses.

The external standard ingredients include compactness, elementary finite-dimensional calculus, the implicit and Cauchy mean-value theorems, strict Jensen, dominated convergence, and Bernoulli-convolution log-concavity via Newton inequalities. Bernstein concentration is a separate standard input to Paper II's toolkit, not to its optimizer theorem. No new audit of the entire cited literature is claimed.

For eventual Lean work:

1. Start with Paper II's deterministic simplex theorem, the two-point sign lemma, elasticity, crossings, and the full tie classification. Its main theorem does not require the probability toolkit to be formalized first.
2. For Paper I, separate a finite Bernoulli-polynomial layer from the analytic recovery-curve conditions. Formalize pivotal masses, shadow positivity and comparison, and the feasible variations generically.
3. Prove the Gamma integral and domination lemmas, endpoint limits, the Riccati barrier argument, and both slope monotonicities. Then assemble shape-greater-than-one optimality and treat the other shapes by their separate boundary arguments.
4. Add finite-support asymptotics only after stating their quantifier order and parameter dependence explicitly. Store ambient assumptions in the statement correspondence, not just source hashes.

The current Mathlib documentation includes `gammaPDFReal`, `gammaMeasure`, positivity/normalization facts, and integral formulas for the Gamma CDF. This is useful starting infrastructure; no library coverage of the paper's mixed tail-ratio or optimizer theorem is being assumed. The repository itself still has no Lean coverage. No formal proof, Lake project, or theorem stub was created in this audit.

**Readiness assessment:** suitable for separate deeper audits now, and for modular formalization after the localized statement/notation cleanup. Not suitable for a claim that formalization will be a mechanical translation with no additional analytic lemmas.

## 9. Checks actually run and their limitations

The rerun of `make test` passed: two exact rational examples, 15 symbolic checks, 56 finite Gamma-ratio cases, 3,840 allocation-tail comparisons, 28 adjacent cloud crossings, 32 cloud-phase interiors, and 256 cloud allocation diagnostics. The latter diagnostics are finite numerical evidence, not proofs.

`make check` passed, including the 35-statement registry, archive and source/PDF manifests, references, citations, links, warning-free local rebuilds, and parity of rebuilt versus tracked PDF text. The rebuilt files have 21 and 13 pages. A new whole-PDF visual audit was not conducted; the mathematical reading was of the complete TeX sources.

Fresh supplemental checks comprise 72 exact symbolic/rational checks: finite Bernoulli pivotal and pair identities, mixed derivatives, the Riccati critical identity differentiated through the full vector field, and exponential boundary-activation ratios. A high-precision diagnostic at `tau=log(3)/(2 log(3/2))` checks the leading tie between supports two and three; the normalized positive difference tends toward the predicted coefficient. The invalid-domain counterexample for the probability guarantee is recorded exactly. These checks are in `fresh_audit_checks.py` and its JSON output.

This is one fresh first-pass audit. It does not repeat the earlier claim of multiple independent reviewers, and it is not human-referee or proof-assistant certification. I did not prove a new global MDS support-phase theorem, undertake a new full novelty search, formally verify the software, or modify any repository.

## 10. Statement correspondence

Line numbers in the following tables refer to the exact raw `.tex` files, not the line numbering of a tool's rendered wrapper. “Identical” compares complete statement environments, not every surrounding assumption or the entire proof. The main Gamma proof was additionally compared as a whole section, and the relevant surrounding assumptions were read separately.

### Paper I

| Number | Stable label | Current lines | v30 lines | Extraction comparison |
|---|---|---:|---:|---|
| 2.1 | `thm:gamma-active-uniform` | 82–104 | 1171–1193 | identical |
| 2.2 | `thm:full-mds-active-uniform` | 106–119 | 1195–1208 | identical |
| 2.4 | `lem:gamma-tail-ratio-bound` | 175–181 | 1264–1270 | identical |
| 2.5 | `lem:scaled-tail-auxiliary-monotonicity` | 247–256 | 1336–1345 | identical |
| 2.6 | `lem:mds-endpoint-cases` | 274–281 | 1363–1370 | identical |
| 2.7 | `lem:support-shadow-kkt-general` | 306–318 | 1395–1407 | identical |
| 2.8 | `lem:pair-shadow-reduction` | 330–353 | 1419–1442 | identical |
| 2.9 | `lem:general-marginal-ratio-shape` | 373–385 | 1462–1474 | identical |
| 2.10 | `lem:pair-shadow-monotonicity` | 406–417 | 1495–1506 | identical |
| 2.11 | `prop:no-three-active-levels` | 432–435 | 1521–1524 | identical |
| 2.12 | `prop:two-level-one-small` | 448–451 | 1537–1540 | identical |
| 2.13 | `lem:one-small-critical-equation` | 477–494 | 1566–1583 | identical |
| 2.14 | `prop:no-one-small-local-max` | 516–519 | 1605–1608 | identical |
| 2.15 | `thm:facewise-active-uniform-maximum` | 640–650 | 1729–1739 | identical |
| 3.1 | `prop:mds-small-depth` | 684–706 | 1773–1795 | identical |
| 3.2 | `prop:mds-leading-localization` | 741–766 | 1830–1855 | identical |
| 3.4 | `prop:mds-large-depth` | 820–834 | 1909–1923 | identical |
| 3.5 | `prop:mds-barycenter-stability` | 887–919 | 1976–2008 | identical |
| 4.1 | `prop:common-recovery-active-uniform` | 1047–1087 | 2757–2797 | identical |
| 5.1 | `prop:recovery-perturbation` | 1224–1254 | 3339–3369 | identical |

### Paper II

| Number | Stable label | Current lines | v30 lines | Extraction comparison |
|---|---|---:|---:|---|
| 2.1 | `thm:active-uniform-terminal-cloud` | 102–118 | 771–787 | identical |
| 2.2 | `thm:terminal-cloud-staircase` | 120–170 | 853–903 | identical |
| 3.1 | `thm:abstract-two-point-collapse` | 178–200 | 1116–1138 | identical |
| 3.2 | `lem:two-point-radial-collapse` | 206–223 | 707–724 | identical |
| 4.1 | `cor:cloud-full-support` | 407–413 | 1031–1037 | same statement; stable label added |
| 4.2 | `cor:cloud-localization` | 415–429 | 1039–1053 | same statement; stable label added |
| 5.1 | `thm:poissonized-identity` | 488–506 | 186–221 | changed |
| 5.2 | `thm:dp` | 515–526 | 392–417 | changed |
| 5.3 | `thm:terminal-cloud` | 536–567 | 515–565 | changed |
| 6.1 | `thm:depoissonization` | 597–605 | 262–283 | changed |
| 6.2 | `cor:monotone-transfer` | 625–631 | Consolidated transfer results | new/relabeled |
| 7.1 | `thm:uniform-penalty` | 655–688 | 588–621 | identical |
| 7.2 | `thm:random-environment` | 725–737 | 2998–3059 | changed |
| 7.3 | `thm:annealed-jensen` | 745–762 | 3112–3156 | changed |
| 7.4 | `thm:plugin` | 770–787 | 3194–3265 | changed |

## 11. Handoff to the separate deeper audits

For Paper I, concentrate the next audit on the analytic foundations of Lemma 2.4, the proof that the two Cauchy comparisons give both strict signs in Proposition 2.14, and complete parameter/endpoint handling in Proposition 4.1. The present pass found those arguments sound, but they are the most consequential places for a slower independent verification.

For Paper II, concentrate on a formal version of the two-point sign classification, the global deduction from the adjacent crossings, and a literal hypothesis audit of the compressed probability toolkit. Restore the local corrections before freezing the next audit version.

The main conclusion of this first audit is preservation of the central mathematics, with localized repairs and explicit formalization prerequisites—not unconditional certification of every printed statement.

## Source pointers

All source locations above refer to the pinned repository snapshot and the byte-matched conversation attachments. The supplemental external checks were limited to DLMF Section 8.11(i) (fixed-shape incomplete-Gamma asymptotics) and the current Mathlib Gamma-distribution documentation. Stable locations are recorded here as literal URLs for reproducibility:

```text
https://github.com/long-mathematics/mds-coverage-optimization/tree/d5a8b96201785a02fb93b0cc93ba6a658c55345a
https://dlmf.nist.gov/8.11
https://leanprover-community.github.io/mathlib4_docs/Mathlib/Probability/Distributions/Gamma.html
```
