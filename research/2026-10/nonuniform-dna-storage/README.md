# Nonuniform DNA Storage: Coverage Depth and Active-Uniform Allocation

**Research manuscripts:** Christopher D. Long (and working notes where separately attributed).

This repository concerns unequal DNA-strand sampling, hard-threshold read recovery,
and MDS coding. The central optimization asks whether a budget of Poissonized
read intensities must be spread over all strands or can be concentrated uniformly
on an active subset.

## Main problem

For integers $`1\le k\le n`$, recovery depth $`t\ge1`$, and total budget
$`M>0`$, let $`\lambda_i\ge0`$, $`\sum_i\lambda_i=M`$. With independent
$`C_i\sim\mathop{\mathrm{Poisson}}\nolimits(\lambda_i)`$, put
$`\phi_t(x)=\Pr(\mathop{\mathrm{Poisson}}\nolimits(x)\ge t) =1-e^{-x}\sum_{j=0}^{t-1}x^j/j!`$.
The MDS recovery probability is

```math
S_{n,k,t}(\lambda)=\Pr\{\#\{i:C_i\ge t\}\ge k\}.
```

The *active-uniform theorem claimed in the main manuscript* asserts that
the supremum over $`\lambda`$ is attained by a permutation of
$`(M/q,\ldots,M/q,0,\ldots,0)`$ for an integer $`q\in[k,n]`$, giving

```math
\max_{q=k,\ldots,n}\Pr\{\mathop{\mathrm{Bin}}\nolimits(q,\phi_t(M/q))\ge k\}.
```

This repository archives the complete proof manuscript. **Inclusion does not
constitute an independent referee audit of the general theorem.** In particular,
the one-small root-curve monotonicity and the exclusion of asymmetric
critical patterns should be checked carefully before submission.

## Papers

1. **Active-Uniform Laws for Nonuniform Coverage Depth in DNA Storage**
   — [source](papers/active_uniform_dna_storage.tex) · [PDF](papers/active_uniform_dna_storage.pdf).
   The main Poissonized MDS extremizer, exact identities, bias bounds,
   random-environment results, recovery families, and motif-channel extensions.
2. **Active-Face Allocation Principles for Threshold Recovery and DNA Storage**
   — [source](papers/finite_class_active_face_allocation.tex) ·
   [PDF](papers/finite_class_active_face_allocation.pdf).
   A separate finite-class manuscript with small-class theorems, a
   pair-slice reduction, and open orbit-active-uniform conjectures.

## Computational checks

`python3 -m unittest discover -s tests -v` tests an independent
Poisson-binomial dynamic program against exhaustive enumerations, the
active-uniform binomial identity, and the exact fixed-read multinomial
calculation for small instances. These are consistency tests, **not** proofs
of the optimization conjectures.

Use `python3 scripts/mds_allocation.py --n 7 --k 4 --t 2 --budget 10`
to compare candidate active-support sizes.

## Adjacent projects

- `terminal-flux-calculus`: terminal low-count clouds, entry flux, shotgun sequencing
- `generalized-coupon-collectors`: expiration and collection-time extremality
- `good-turing-risk`: occupancy/frequency-based estimation and active-uniform analogues
- [entropy-constrained-missing-mass](https://github.com/long-mathematics/entropy-constrained-missing-mass):
  existing, separately developed missing-mass project
- [nonuniform-random-permutations](https://github.com/long-mathematics/nonuniform-random-permutations):
  adjacent sampling/order processes, not duplicated here

See [status](docs/STATUS.md), [roadmap](docs/ROADMAP.md), [model dictionary](docs/MODELS.md), and [provenance](docs/PROVENANCE.md).
