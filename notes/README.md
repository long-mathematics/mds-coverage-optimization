# Research supplements

[Resolutions and Reductions for MDS Coverage Open Questions](mds_open_question_resolutions.pdf) ([LaTeX source](mds_open_question_resolutions.tex)) records the December 2, 2026 follow-up results against repository baseline `b2e84517393b`.

This is a supplementary research note alongside the two active papers. Its statements have not been incorporated into the public Hexagon v1 editions. The current [open-question ledger](../docs/OPEN_QUESTIONS.md), [theorem status](../THEOREM_STATUS.md), and [integration record](../docs/INTEGRATION_AUDIT.md) specify the new results and remaining scope.

The note proves a range of fixed-read active-uniform optimizers, an initial fixed-read support staircase, the quota-two integer expected-count no-skips theorem, a complete two-type quota-two risk phase diagram, and sharp Gamma constants in two specific regimes. The all-budget fixed-read conjecture and the universal sharp Gamma constant remain open.

Run `make test`, `make pdf`, and `make check` from the repository root. The seven new verification scripts live in [scripts](../scripts), and their generated outputs go to `build/checks/`. The PDF build and context-sensitive statement registry include this supplement. The note's appendix reproduces the exact finite certificate used with the analytic infinite-tail bound for the expected-count theorem.

The proofs and independent assistant audits are distinct from the finite diagnostics. No proof-assistant certification is claimed.
