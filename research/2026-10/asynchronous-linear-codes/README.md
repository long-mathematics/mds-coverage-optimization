# Asynchronous sampling of linear-code columns

The [subspace calculation](subspaces-and-schedules.md) applies lattice Möbius inversion after conditioning on exogenous read counts. It assumes independent draws within and across blocks conditional on the counts, with replacement from the fixed block laws. Counts themselves may be correlated. The note also gives a hyperplane-cover obstruction to a perfect one-round layout.

The [adaptive calculations](adaptive-and-perfect-layouts.md) treat different assumptions, including a scheduler able to observe the collected columns. The geometric-ladder result uses fresh independent trials with fixed per-stage success probabilities. The open intermediate simplex inequality, noisy extensions and proposed generalizations are described in their original scope.

Run `python3 verify_subspaces.py` to compare the Möbius prediction with enumeration of sampled columns over binary fields for deterministic and correlated exogenous count schedules. This check concerns the finite spanning law.
