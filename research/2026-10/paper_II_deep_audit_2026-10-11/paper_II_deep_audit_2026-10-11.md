# Deep mathematical audit of Paper II

**Paper:** *Nonuniform Coverage and the Terminal-Cloud Staircase*  
**Repository:** `long-mathematics/mds-coverage-optimization`  
**Audited commit:** `471e88fbf383095f79b5884717b20c676a3fd18b`  
**Date:** October 11, 2026  
**Scope:** Complete mathematical audit of the expected-cloud optimizer and staircase, followed by the probability, concentration, de-Poissonization, random-environment, and calibration toolkit. This is not proof-assistant certification and does not audit novelty beyond the cited prior-art checks.

## Executive verdict

Paper II passes this deep audit.

I found:

- no fatal or major mathematical defect;
- no principal theorem that needs to be weakened;
- no incorrect equality case;
- no missing hypothesis in the corrected principal or probability-toolkit statements;
- no transfer of an optimizer conclusion from Poissonized to fixed-read sampling;
- no conflation of the expected-cloud objective with MDS success probability.

The two principal results are supported:

1. every minimizer of the expected hard-threshold terminal cloud is active-uniform;
2. the optimal support follows the exact adjacent-support staircase stated in the manuscript.

The probability toolkit is also correct under its stated hypotheses.

The audit identifies four clarity/formalization improvements and two optional strengthenings. None changes a headline theorem.

## Severity table

| Classification | Count |
|---|---:|
| Fatal or major defects | 0 |
| Principal theorem statements requiring correction | 0 |
| Equality cases requiring correction | 0 |
| Local clarity/formalization improvements | 4 |
| Optional strengthenings | 2 |

---

## 1. Model and objective

For independent counts
```math
N_i\sim\mathop{\mathrm{Poisson}}\nolimits(Mp_i),
\qquad p\in\Delta_n,
```
type $`i`$ is defective when $`N_i\lt t`$. Hence
```math
U_{M,t}=\sum_{i=1}^n\mathbf 1_{\{N_i\lt t\}}
```
is a sum of independent Bernoulli variables and
```math
\Lambda_t(M;p)
=\mathbb E U_{M,t}
=\sum_{i=1}^n\psi_t(Mp_i),
```
where
```math
\psi_t(x)=e^{-x}\sum_{r=0}^{t-1}\frac{x^r}{r!}.
```

For $`t=1`$, strict convexity of $`e^{-Mx}`$ gives unique full uniformity for $`M>0`$. At $`M=0`$, every sampling law ties; the manuscript correctly excludes that endpoint from the optimizer-uniqueness theorems.

For $`t\ge2`$,
```math
\psi_t''(x)
=\frac{e^{-x}x^{t-2}}{(t-1)!}\bigl(x-(t-1)\bigr),
```
so ordinary global Jensen or Schur-convexity cannot prove the result. The paper correctly uses a two-point crossing-collapse argument instead.

**Verdict:** model, objective, and scope are correct.

---

## 2. Abstract two-point collapse theorem

Let
```math
F(\lambda)=\sum_{i=1}^n f(\lambda_i)
```
on the compact simplex $`\lambda_i\ge0`$, $`\sum_i\lambda_i=M`$. Assume that for every pair sum $`S`$, all minimizers of
```math
h_S(a)=f(a)+f(S-a)
```
belong to $`\{0,S/2,S\}`$.

A global minimizer of $`F`$ exists by compactness and continuity. If two positive coordinates are unequal, their pair coordinate $`a`$ lies strictly outside $`\{0,S/2,S\}`$. It therefore cannot minimize $`h_S`$. Replacing the pair by an actual minimizer of $`h_S`$ strictly decreases the total objective, a contradiction.

Thus all positive coordinates are equal. If their number is $`q`$, they equal $`M/q`$, and the value is
```math
(n-q)f(0)+qf(M/q).
```

Conversely, every support size attaining the finite minimum gives a global active-uniform minimizer.

**Verdict:** correct and complete.

**Clarity improvement 1:** add one sentence at the start of the proof noting compactness and existence of a global minimizer. This is already implicit but useful for formalization.

---

## 3. Two-point radial collapse for the Poisson lower tail

For $`t\ge2`$,
```math
\psi_t'(x)
=-e^{-x}\frac{x^{t-1}}{(t-1)!}.
```
Define
```math
g(x)=e^{-x}\frac{x^{t-1}}{(t-1)!}.
```
For fixed $`S>0`$,
```math
h_S'(a)=-g(a)+g(S-a).
```

On $`0\lt a\le S/2`$, set
```math
G(a)=\log\frac{g(a)}{g(S-a)}
=(t-1)\log\frac{a}{S-a}+S-2a.
```
Then
```math
G'(a)
=(t-1)\frac{S}{a(S-a)}-2
```
and
```math
G''(a)
=-(t-1)\frac{S(S-2a)}{a^2(S-a)^2}<0
\qquad(0\lt a\lt S/2).
```

Moreover,
```math
G(0+)=-\infty,
\qquad
G(S/2)=0.
```

Strict concavity implies exactly one of two sign patterns on the half interval:

- $`G<0`$ throughout $`(0,S/2)`$;
- or one interior zero $`a_0`$, with $`G<0`$ before $`a_0`$ and $`G>0`$ after it.

Since
```math
\mathop{\mathrm{sgn}}\nolimits h_S'(a)=-\mathop{\mathrm{sgn}}\nolimits G(a),
```
the function $`h_S`$ either increases throughout the half interval, or first increases and then decreases. In either case its minimum on $`[0,S/2]`$ occurs at $`0`$ or $`S/2`$. Symmetry supplies $`S`$.

No other interior point can tie the global minimum: if it did, it would itself be a minimizer outside the classified set.

**Verdict:** correct, including strictness and all possible equality patterns.

The proof is stronger than a local curvature argument. It classifies the full pair objective for every $`S>0`$.

---

## 4. Active-uniform optimizer and equality cases

Apply the abstract collapse theorem to $`f=\psi_t`$. Since $`\psi_t(0)=1`$, support size $`q`$ has value
```math
\mathcal L_q(M)
=(n-q)+q\psi_t(M/q).
```

Therefore:

- every global minimizer is uniform on its positive support;
- every support size minimizing $`\mathcal L_q(M)`$ produces global minimizers;
- every permutation of the corresponding active-uniform vector is a minimizer;
- there are no additional non-active-uniform minimizers.

The change of variables $`\lambda_i=Mp_i`$ is a bijection between the sampling simplex and the fixed-total-intensity simplex because $`M>0`$.

**Verdict:** complete classification, not merely existence of one symmetric minimizer.

---

## 5. Efficiency elasticity and the unique critical scale

Write
```math
A_q(M)=q\phi_t(M/q)
```
so that minimizing $`\mathcal L_q`$ is equivalent to maximizing $`A_q`$. Define
```math
a_t(x)=\frac{\phi_t(x)}x.
```

For $`t\ge2`$, introduce
```math
s_t(x)=\frac{x\phi_t'(x)}{\phi_t(x)}.
```
Using
```math
\phi_t(x)=e^{-x}\sum_{r=t}^{\infty}\frac{x^r}{r!},
\qquad
\phi_t'(x)=e^{-x}\frac{x^{t-1}}{(t-1)!},
```
one obtains
```math
s_t(x)
=
\frac{1}{
 (t-1)!\displaystyle\sum_{\ell=0}^{\infty}
 \frac{x^\ell}{(t+\ell)!}
}.
```

The denominator is strictly increasing for $`x>0`$, so $`s_t`$ is strictly decreasing. Its endpoint limits are
```math
s_t(0+)=t,
\qquad
s_t(\infty)=0.
```
Hence there is a unique $`\rho_t>0`$ satisfying
```math
s_t(\rho_t)=1
\iff
\rho_t\phi_t'(\rho_t)=\phi_t(\rho_t).
```

Also,
```math
\frac{d}{d\log x}\log a_t(x)=s_t(x)-1.
```
Thus $`a_t`$ increases strictly on $`(0,\rho_t)`$ and decreases strictly on $`(\rho_t,\infty)`$.

For $`t=1`$,
```math
a_1'(x)=\frac{(x+1)e^{-x}-1}{x^2}<0,
```
because $`e^x>1+x`$ for $`x>0`$.

**Verdict:** correct.

**Clarity improvement 2:** include the displayed one-line derivative proof for the $`t=1`$ monotonicity rather than calling it immediate.

---

## 6. Unique adjacent crossings

Fix $`0\lt c<1`$ and set
```math
D_c(x)=\log a_t(x)-\log a_t(cx).
```
Then
```math
D_c'(x)
=\frac{s_t(x)-s_t(cx)}x<0.
```

At the efficiency peak,
```math
D_c(\rho_t)>0
```
because $`c\rho_t<\rho_t`$ lies on the increasing branch. At $`\rho_t/c`$,
```math
D_c(\rho_t/c)<0
```
because $`\rho_t/c>\rho_t`$ lies on the decreasing branch.

Therefore $`D_c`$ has exactly one zero
```math
\xi(c)\in(\rho_t,\rho_t/c).
```

For adjacent supports $`q,q+1`$, take
```math
c=\frac q{q+1},
\qquad x=\frac Mq.
```
The equality $`A_q(M)=A_{q+1}(M)`$ is exactly
```math
a_t(x)=a_t(cx).
```
Thus
```math
\beta_q=q\,\xi\!\left(\frac q{q+1}\right)
```
is the unique crossing and
```math
q\rho_t<\beta_q<(q+1)\rho_t.
```

The crossing orientation is
```math
A_q>A_{q+1}\quad(M<\beta_q),
\qquad
A_q\lt A_{q+1}\quad(M>\beta_q).
```

**Verdict:** correct, including uniqueness and orientation.

---

## 7. Ordering the phase boundaries and the global staircase

The interval bounds immediately give
```math
\beta_q<(q+1)\rho_t<\beta_{q+1}.
```
Hence
```math
0<\beta_1<\cdots<\beta_{n-1}.
```

If
```math
\beta_{q-1}\lt M<\beta_q,
```
then every crossing below $`q`$ has already occurred and every crossing at or above $`q`$ has not. Therefore
```math
A_1<\cdots\lt A_q>A_{q+1}>\cdots>A_n.
```
So $`q`$ is uniquely optimal.

At $`M=\beta_q`$, strict adjacent comparisons on both sides give
```math
A_q=A_{q+1}
```
and every other support is strictly worse.

Combined with the active-uniform theorem, the allocation equality cases are:

- off a boundary: all permutations of the unique $`q`$-support active-uniform allocation;
- at $`\beta_q`$: all permutations of the $`q`$-support and $`(q+1)`$-support active-uniform allocations, and no others.

For $`t=1`$, full support is uniquely optimal for every $`M>0`$.

**Verdict:** global deduction is complete; there is no hidden passage from pairwise to global optimality.

---

## 8. Full support and support localization

The full-support corollary follows directly:

- full uniformity is optimal iff $`M\ge\beta_{n-1}`$;
- it is unique for $`M>\beta_{n-1}`$;
- at equality it ties only with support $`n-1`$.

The localization corollary is also correct. If an interior support $`q`$ is optimal, then
```math
\beta_{q-1}\le M\le\beta_q.
```
Using
```math
(q-1)\rho_t<\beta_{q-1},
\qquad
\beta_q<(q+1)\rho_t,
```
gives
```math
q-1<\frac M{\rho_t}\lt q+1.
```
Thus $`q`$ is either
```math
\left\lfloor\frac M{\rho_t}\right\rfloor
\quad\text{or}\quad
\left\lceil\frac M{\rho_t}\right\rceil.
```
The support endpoints are handled by clipping to $`[1,n]`$. At a phase boundary, the two tied supports are exactly the floor and ceiling.

**Verdict:** true as stated.

**Clarity improvement 3:** add this short proof after the localization corollary. The current manuscript states the correct corollary without a proof environment.

---

## 9. Examples

The numerical examples are correct.

For $`n=2,t=2,M=1`$,
```math
\mathcal L_1=1+2e^{-1}<3e^{-1/2}=\mathcal L_2.
```

For $`t=2`$,
```math
\rho_2=1.793282132900761\ldots
```
solves
```math
e^{\rho_2}=1+\rho_2+\rho_2^2.
```

For $`n=10`$, the displayed winners at budgets $`5,10,20`$ are respectively
```math
q=3,\quad q=6,\quad q=10.
```

---

## 10. Independent recovery and Poisson-binomial representation

Conditional on the full count vector, assume:

- reconstruction decisions are independent across types;
- type $`i`$'s success probability is $`s_i(N_i)`$.

Because the Poisson-split counts $`N_i`$ are independent and each conditional factor depends only on $`N_i`$, averaging the conditional product factorizes:
```math
\Pr(B=b)
=
\prod_i
\mathbb E\!\left[
s_i(N_i)^{b_i}(1-s_i(N_i))^{1-b_i}
\right].
```
Thus the $`B_i`$ are independent Bernoulli variables with
```math
\theta_i(M)=\mathbb E s_i(N_i).
```

The probability-generating function and coefficient formula are exact. At $`M=0`$, only the $`r=0`$ term remains, so
```math
\theta_i(0)=s_i(0).
```

**Verdict:** correct. The explicit full-count conditional-independence hypothesis is essential and present.

---

## 11. Dynamic program, continuity, and monotonicity

The recurrence
```math
d_i(j)
=(1-\theta_i)d_{i-1}(j)
+\theta_i d_{i-1}(j-1)
```
computes the lower tail exactly in $`O(nk)`$ arithmetic operations and $`O(k)`$ memory once the $`\theta_i`$ are known.

For continuity, on $`0\le M\le A`$,
```math
\left|
s_i(r)e^{-Mp_i}\frac{(Mp_i)^r}{r!}
\right|
\le \frac{A^r}{r!}.
```
The dominating series is summable, so each $`\theta_i`$ is continuous by uniform convergence on compact budget intervals. The Poisson-binomial tail is a polynomial in the $`\theta_i`$, hence continuous.

If each $`s_i`$ is nondecreasing, couple counts by Poisson increments and decisions by common independent uniforms. Each recovery indicator is then nondecreasing in $`M`$, so the success probability is nondecreasing.

**Verdict:** correct.

For formalization, the proof could mention explicitly that $`p_i\le1`$ is used in the bound $`A^r/r!`$.

---

## 12. Concentration bounds

The defect indicators are independent Bernoulli variables. Therefore
```math
\Lambda=\sum_i\psi_t(Mp_i),
\qquad
V=\sum_i\psi_t(Mp_i)(1-\psi_t(Mp_i)).
```

Bernstein's inequality for centered independent variables bounded in absolute value by one gives both displayed one-sided inequalities:
```math
\Pr(U-\Lambda\ge s),
\quad
\Pr(U-\Lambda\le-s)
\le
\exp\!\left(
-\frac{s^2}{2V+2s/3}
\right).
```

The MDS failure event is
```math
U\ge n-k+1.
```
It is contained in
```math
U\ge n-k,
```
so the manuscript's bound using $`s=n-k-\Lambda`$ is valid, although intentionally one integer unit looser than possible.

Similarly, for $`S=\sum B_i`$, the event $`S\lt k`$ is contained in
```math
S-\mu\le-(\mu-k),
```
so the general bound is valid. The displayed sufficient margin follows from
```math
a\ge\sqrt{2vL}+\frac{2L}{3}
\quad\Longrightarrow\quad
a^2\ge L\left(2v+\frac{2a}{3}\right).
```

**Verdict:** correct.

**Optional strengthening 1:** replace the failure deviations by
```math
n-k+1-\Lambda
\quad\text{and}\quad
\mu-k+1
```
when positive. The current versions remain valid and simpler.

---

## 13. De-Poissonization sandwich

Construct all fixed-read count vectors from one infinite sequence of iid labels. If
```math
T_\lambda\sim\mathop{\mathrm{Poisson}}\nolimits(\lambda)
```
is independent, then the random prefix count $`C^{(T_\lambda)}`$ has independent Poisson coordinates of means $`\lambda p_i`$.

For $`\lambda_-=(1-\varepsilon)m`$, on $`T_{\lambda_-}\le m`$,
```math
C^{(T_{\lambda_-})}\le C^{(m)}
```
coordinatewise. Monotonicity of $`A`$ gives
```math
\Pi_{\lambda_-}(A)
\le P_m(A)+\Pr(T_{\lambda_-}>m).
```

For $`\lambda_+=(1+\varepsilon)m`$, on $`T_{\lambda_+}\ge m`$,
```math
C^{(m)}\le C^{(T_{\lambda_+})},
```
giving
```math
P_m(A)
\le\Pi_{\lambda_+}(A)+\Pr(T_{\lambda_+}\lt m).
```

The exponential-moment calculation yields exactly the two displayed errors:
```math
e^{-m[-\log(1-\varepsilon)-\varepsilon]},
\qquad
e^{-m[\varepsilon-\log(1+\varepsilon)]}.
```

The strict events $`T>m`$ and $`T\lt m`$ are bounded by the corresponding standard Chernoff events at threshold $`m`$, so there is no off-by-one error.

For $`m=0`$, the source handles the case separately. In fact
```math
P_0(A)=\Pi_0(A)
```
exactly; the displayed formulas remain valid but loose because both error terms equal one.

**Verdict:** correct.

The manuscript appropriately states that this is a fixed-law probability transfer, not an exact fixed-read optimizer theorem.

---

## 14. Randomized monotone recovery rules

Use independent uniforms $`U_i`$ and define recovered type $`i`$ by
```math
U_i\le s_i(c_i).
```

For each fixed $`u`$, if every $`s_i`$ is nondecreasing and the recovery family is upward closed, the induced event is increasing in the count vector. Apply the de-Poissonization sandwich for each fixed $`u`$ and then average over $`U`$. The error bounds do not depend on $`u`$.

**Verdict:** correct.

**Clarity improvement 4:** state the final averaging-over-$`U`$ step explicitly. It is implicit in the current short proof.

---

## 15. Uniform benchmark and perturbative bias

For $`t=1`$,
```math
\Lambda_1(M;p)=\sum_i e^{-Mp_i}.
```
Strict Jensen gives
```math
\Lambda_1(M;p)\ge ne^{-M/n}
```
with equality only at full uniformity for $`M>0`$.

Writing
```math
p_i=\frac{1+\varepsilon_i}{n},
\qquad \sum_i\varepsilon_i=0,
\qquad \alpha=\frac Mn,
```
Taylor's formula
```math
e^{-x}=1-x+\frac{x^2}{2}+\rho(x),
\qquad
|\rho(x)|\le\frac{|x|^3e^{|x|}}6
```
gives exactly the displayed expansion and remainder.

**Verdict:** correct.

**Optional strengthening 2:** the expansion remains valid when
```math
\varepsilon_i=-1
```
—that is, when $`p_i=0`$. The manuscript assumes $`\varepsilon_i>-1`$, thereby restricting the expansion to strictly positive sampling laws for no mathematical necessity. Replacing $`>-1`$ by $`\ge-1`$ is safe.

---

## 16. Random environments

Conditional on a random probability vector $`P`$, the fixed-law Poisson-binomial formulas apply with parameters
```math
\phi_t(MP_i).
```
The unconditional success probability is the expectation of the conditional one.

If
```math
\Pr(q_M(P)\ge1-\delta)\ge1-\eta,
```
then
```math
\mathbb E q_M(P)
\ge
(1-\delta)\Pr(q_M(P)\ge1-\delta)
\ge
(1-\delta)(1-\eta).
```

The corrected domains $`0<\delta,\eta<1`$ are present.

**Verdict:** correct.

For eventual formalization, it would be useful to restate $`1\le k\le n`$ and integer $`t\ge1`$ locally rather than relying on the paper's ambient model.

---

## 17. Annealed one-read penalty

For every coordinate,
```math
\mathbb E e^{-MP_i}
\ge e^{-M\mathbb EP_i}
=e^{-M/n}.
```
Summing gives the annealed lower bound.

Each Jensen gap is nonnegative. Equality in the sum therefore forces equality coordinatewise, and strict convexity yields
```math
P_i=1/n
\quad\text{almost surely for every }i.
```

The stochastic Taylor expansion follows by the same deterministic remainder bound followed by expectation. Since $`P`$ is a probability vector,
```math
\sum_i\varepsilon_i=0
```
almost surely.

**Verdict:** correct, including the equality case.

---

## 18. Conservative calibration guarantee

For deterministic lower intensities $`0\le\ell_i\le p_i`$,
```math
\phi_t(M\ell_i)\le\phi_t(Mp_i).
```
Coupling lower and true Bernoulli variables by common uniforms gives coordinatewise domination, hence
```math
\underline q_\ell(M)\le q_p(M).
```

For random calibration, on the simultaneous-good event
```math
\widehat\ell_i\le p_i\quad\forall i,
```
the deterministic bound applies at the measurable selected depth $`M(\widehat\ell)`$. The stipulated fresh sequencing randomness gives the stated conditional model. If the lower model has success probability at least $`1-\delta`$, then
```math
\Pr(\text{success})
\ge(1-\delta)(1-\eta).
```

The lower bounds need not sum to one. They are lower intensity coordinates, and renormalizing them would generally destroy coordinatewise domination.

**Verdict:** correct. The feasibility caveat is necessary and correctly stated.

---

## 19. Equality and endpoint table

| Regime | Complete conclusion |
|---|---|
| $`M=0`$ | Every sampling law has expected cloud $`n`$; excluded from uniqueness theorems |
| $`M>0,t=1`$ | Full uniformity uniquely minimizes |
| $`M>0,t\ge2`$, phase interior | Exactly the permutations of one active-uniform support $`q`$ minimize |
| $`M=\beta_q`$ | Exactly the permutations of the support-$`q`$ and support-$`q+1`$ active-uniform vectors minimize |
| $`M>\beta_{n-1}`$ | Full uniformity uniquely minimizes |
| $`M=\beta_{n-1}`$ | Full uniformity ties only with support $`n-1`$ active-uniform laws |
| $`n=1`$ | Immediate single allocation |
| Random-environment equality | Two-stage lower bound need not be sharp; no unsupported equality claim |
| Annealed Jensen equality | Environment is almost surely uniform coordinatewise |

No equality case is missing or incorrect.

---

## 20. Prior-art and citation check

The cited Anceaume–Busnel–Schulte-Geers–Sericola result does establish stochastic optimality of the almost-uniform law for collecting a prescribed number of distinct coupons, matching the manuscript's first-copy reference. The cited Abraham–Feldman–Yaakobi preprint treats computational evaluation for arbitrary sampling probabilities and multiple-copy/subset targets. The cited DNA-storage paper is indeed a coverage-depth study. None is used as a proof of the new terminal-cloud staircase.

---

## 21. Independent diagnostics

The independent script in this audit did not import repository code. It completed:

- 16 exact symbolic derivative identities;
- 139,720 two-point collapse grid checks;
- 760 adjacent crossing computations;
- 760 phase-interior winner checks;
- 760 localization checks;
- 1,500 exact dynamic-program comparisons;
- 12,000 exact finite Bernstein-tail comparisons;
- 2,000 exact finite de-Poissonization inequalities;
- 6,000 Taylor-remainder checks;
- 5,000 calibration domination checks;
- 2,460 finite two-stage environment checks;
- 2,000 annealed Jensen checks.

No check failed. The tiny negative recorded minimum grid and Taylor slacks are at double-precision roundoff scale and were well within the stated test tolerances.

These computations are supplementary evidence, not proofs of the continuum statements.

---

## 22. Formalization readiness

Paper II is well suited to be the first formalization target in the repository.

A natural dependency order is:

1. finite simplex and active support;
2. abstract two-point collapse;
3. Poisson lower-tail derivative identities;
4. strict concavity and sign classification of $`G`$;
5. active-uniform minimizer classification;
6. elasticity $`s_t`$, unique $`\rho_t`$, and unimodality of $`a_t`$;
7. strict decrease of $`D_c`$;
8. adjacent crossing and ordered phase boundaries;
9. complete tie classification and support localization;
10. independent Bernoulli algebra and dynamic program;
11. prefix coupling and Poisson Chernoff bounds;
12. calibration and random-environment conditioning.

The four recommended local clarifications should be applied before declaring a formalization baseline, but they do not block the deeper mathematical verdict.

## Final verdict

The expected-cloud optimizer theorem, exact support staircase, probability toolkit, fixed-read transfer, and calibration guarantees are mathematically sound as currently stated.

No headline claim should be withdrawn or weakened.

The appropriate next repository action is a clarity-only patch containing:

1. compactness/existence in the abstract collapse proof;
2. the derivative proof for $`a_1`$;
3. a proof of the support-localization corollary;
4. the averaging step in the randomized monotone-transfer corollary.

The boundary extension $`\varepsilon_i\ge-1`$ and integer-sharpened concentration gaps are optional strengthenings rather than corrections.
