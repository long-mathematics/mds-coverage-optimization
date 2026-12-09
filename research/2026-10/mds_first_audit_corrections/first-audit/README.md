# First audit evidence package

Start with FIRST_AUDIT_2026-10-11.md. No corrections have been applied to manuscripts or to GitHub.

The manifest identifies the audited bytes. statement_comparison.json maps all 35 labeled statements to v30. The diff files show statement condensation and the nearly unchanged Gamma core.

fresh_audit_checks.py runs with sympy 1.14.0 and mpmath 1.3.0 and emits JSON. It contains finite checks, not a continuum proof or Lean formalization. The recorded rerun results and logs come from the existing repository checks.

compare_sources.py records the extraction comparison and uses the audit's original absolute input paths; adapt its root paths to rerun it on a checkout. Its newer correspondence corrections are already recorded in statement_comparison.json (the two corollaries gained labels).
