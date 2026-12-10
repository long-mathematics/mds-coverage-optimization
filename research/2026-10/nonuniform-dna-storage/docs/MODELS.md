# Model dictionary

**Poissonized model.** Given total read intensity M and allocation p,
$`C_i\sim\mathrm{Pois}(Mp_i)`$ are independent. Strand i is recovered
iff $`C_i\ge t`$. The total recovered count is Poisson-binomial.

**Fixed-read model.** Given integer m, the joint count vector is
$`C\sim\mathrm{Multinomial}(m;p_1,\ldots,p_n)`$; the coordinates are dependent.
Poissonizing m gives independent coordinates but does *not* prove exact
multinomial allocation optimality.

**Terminal cloud.** $`Z=\sum_i1_{\{C_i\lt t\}}`$, with expectation
$`\sum_i e^{-Mp_i}\sum_{j=0}^{t-1}(Mp_i)^j/j!`$.
Minimizing E[Z] and maximizing P(Z<=n-k) are different objectives.

**Finite recovery families.** An upward-closed family of subsets of recovered
strands replaces the MDS rule |R|>=k. Symmetry/orbit structure affects
admissible reductions.

**Class-biased model.** Different classes can have different recovery curves
and cost multipliers; literal uniformity across classes need not hold.
