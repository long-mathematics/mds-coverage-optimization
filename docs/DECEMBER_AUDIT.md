# Submission audit, December 1, 2026

Scope covers the two active manuscripts at baseline `0b2504e`. The archived v30 manuscript is a provenance record. This is an AI-assisted mathematical and literature audit. Both manuscripts have analytic proofs and partial human review.

## Paper I

I checked the Gamma tail-ratio differential equations, the interior-minimum contradiction for the mixed bound, the signs of both slopes, the shadow comparison after removing three coordinates, and the one-small feasible second variation. At boundary faces the proof separately treats support smaller than the recovery threshold, the one-success and all-success events, and activation of a zero coordinate at shapes below and equal to one. For the support diagram I checked the signs of the two endpoint quantile ratios, including a leading-coefficient tie, the density-ratio calculation at a crossing, the positive-measure shell in the Prékopa argument, and the ordering of adjacent crossings when the initial support exceeds the threshold. I found no gap in those arguments.

Three additions sharpen the scope.

- At the zero Hessian the one-distinguished-coordinate path has a derivative of the same strict sign on both sides. This settles the previously unclassified saddle.
- At fixed threshold and shape, the late transition budgets have an explicit expansion through the constant after scaling by q(q+1). The proof brackets the zero with uniform failure-tail estimates. Fixed-parameter large-budget asymptotics alone would not justify this step.
- At the minimum feasible number of reads, extracting the first nonzero coefficient gives the exact fixed-read maximum. Liu, Ma and Zhu already cover this extremal polynomial via Turán inducibility. The manuscript credits that overlap and gives the direct Poissonized derivation.

**Assessment:** the continuous allocation classification and full phase diagram stand independently of the fixed-read endpoint. The transverse crossings, equality cases, and late-transition expansion justify submission.

## Paper II

I checked the compactness and pairwise-collapse argument, the sign change of the derivative on a half-pair, uniqueness and strict ordering of adjacent crossings, and clipping at either endpoint. The coverage toolkit was checked separately for conditional independence, the first failing integer in the concentration bound, conditioning on the random total, monotonicity of reconstruction, and measurability and feasibility of the calibration rule.

- The integral for the reciprocal Gamma elasticity extends the complete staircase to noninteger shapes greater than one. Strict convexity covers all shapes at or below one.
- With exactly m reads the marginals are binomial. The derivative comparison on a two-coordinate slice shows that for m at least 2t every optimizer is uniform over its positive support. The case where those two coordinates sum to one needs its own argument. Before 2t reads, support capacity determines every maximizer, including unequal two-type laws at the exceptional budget 2t−1.
- The probability of recovering at least k types depends on the joint multinomial counts. The new fixed-read mean result uses only marginals.

**Assessment:** the ordered Poisson/Gamma phase boundaries and exact fixed-read equality classification are self-contained and justify a separate submission.

## Bibliography and overlap

The title, author, year, venue or preprint identifier of each reference were checked against arXiv, publisher or library records, or DOI metadata. The two companion entries point to their sources. The manuscripts now cite the ISIT version of Abraham–Feldman–Yaakobi and the journal version of Segura, and distinguish the two similarly titled papers by Sun and Zhang. The classical sources on Bernoulli log-concavity, log-concave measures, concentration, and coupon collection support specific steps or background.

The December 1 search included arXiv's latest-announcement order for coverage depth, coded coupons, coupon collectors, multinomial occupancy, and Gamma order statistics, as well as title and subject searches for resource allocation, inducibility and stochastic comparisons. Hexagon's works API was searched for MDS, coverage depth, coupon, occupancy, Gamma order, recovery threshold and resource allocation. The closest records were read against the results above.

| Work | Relevance and boundary |
|---|---|
| [Dupraz et al., November 28](https://arxiv.org/abs/2611.38816) | Optimizes the allocation of coding rate between two codes under given sampling laws for average read cost. |
| [Cao and Kiah, November 30](https://arxiv.org/abs/2611.41171) | Optimizes a sampling ratio for mean access to a specified information symbol. The recovery event and objective differ. |
| [Gross et al.](https://arxiv.org/abs/2610.07370) and [Kong et al.](https://arxiv.org/abs/2610.02931) | Optimize code structure or a distributed partition for spanning recovery. |
| [Cao, Zhou and Chen](https://doi.org/10.1093/bib/bbag303) and [Abraham, Feldman and Yaakobi](https://arxiv.org/abs/2601.12351) | Analyze nonuniform channels or compute multiple-copy collection quantities for a specified sampling law. |
| [Yuster](https://doi.org/10.1016/j.jctb.2025.11.006) and [Liu, Ma and Zhu, Theorem 3.1](https://arxiv.org/abs/2601.10548v2) | Direct overlap at the first feasible fixed-read deadline. The positive-budget Gamma crossing and finite-read mean theorems address different functions. |
| [Ağralı and Geunes](https://doi.org/10.1016/j.ejor.2007.10.060) | Related separable resource-allocation model with S-shaped returns. The present Gamma and binomial density formulas give the pair and equality arguments. |
| [Zderzhikov and Shabanov](https://arxiv.org/abs/2611.38970), [Long on group drawings](https://hexagonmath.org/2611.00814v2), and [Long on residual mass](https://hexagonmath.org/2612.00065) | Group-draw and residual-mass comparisons. The Poissonized package result with singleton packages already gives Paper I’s all-types endpoint for every integer multiplicity. It does not give the intermediate-k staircase. |

The [expected missing-mass paper](https://hexagonmath.org/2611.00732) weights unobserved indicators by their sampling probabilities and imposes an entropy constraint. Paper II counts unweighted defects.

The search found no source establishing either full manuscript's combination of results. Indexing lag and differences in terminology limit any priority claim.

## Outstanding problems

This list describes the deposited v1 manuscripts. The [follow-up results and remaining questions](OPEN_QUESTIONS.md) give the current research status.

1. For a deterministic read budget later than the first feasible deadline, determine which sampling law maximizes the probability that at least k types each receive t copies, particularly for 1 < k < n and t > 1. A first task is to decide if an equal-on-support optimizer always exists. The equality cases may be richer under fixed reads.
2. When the deadline-optimal support changes, minimize the mean time to recover k types over a single fixed sampling law. In the regimes where one law dominates at every deadline, integrating the survival probability already gives a mean-time optimum.
3. Determine how the support maximizing the fixed-read expected count changes as the integer read budget increases. Paper II now gives a finite comparison at each budget and its exceptional ties. A phase law across budgets would go further.
4. Determine the optimizer structure with heterogeneous thresholds, responses or resource costs, and for risk-sensitive terminal-cloud objectives. The exchange arguments use identical responses.
5. Find uniform crossing estimates when k or the shape grows with q. Paper I's expansion holds for fixed k and shape. The best universal lower constant in its mixed Gamma tail-ratio inequality is also undetermined here.

## Verification

The standard test and rebuild targets check the tracked PDFs, statements, references, frozen archive, symbolic identities and finite calculations. The new regression script checks fixed-read means and tie classifications exactly on the 91 three-type laws with denominator 12, and brackets representative high-support Gamma transitions at 50-decimal precision. The numerical tests supplement the proofs.

The original PDF comparison used Poppler's inferred reading order. Ubuntu 24.04 and 26.04 placed a superscript on different sides of the extracted sum in Paper I, and ordered a summation index differently in Paper II. Rebuilding with both TeX stacks gave identical full content-stream text for each pair. The validator now compares that order with `pdftotext -raw`, retaining every non-whitespace glyph and page number. The source and tracked-PDF hashes remain separate checks. All 30 and 16 pages were visually inspected.
