MDS active-uniform / Gamma extension: reproducibility bundle
Audit date: 11 October 2026

The complete analytical proof is in the accompanying PDF and editable LaTeX,
mds_active_uniform_audit_gamma_extension. The script supplies independent
consistency checks, not a proof of an infinite family of inequalities.

Contents
  mds_gamma_verify.py             Exact and numerical verification script
  mds_gamma_verify_results.json   Output from the successful default run
  requirements.txt               Dependency versions used in that run
  version_provenance.json         Attachment hashes and version-search scope
  mds_section_v27_to_v29.diff     Exact MDS-section comparison

Run the default checks with Python 3:
  python3 mds_gamma_verify.py > results.json

For the larger 80,000-case exact integer-coefficient grid:
  python3 mds_gamma_verify.py --full > results-full.json

The script exits with status zero if its checks pass. Its deterministic
allocation sample checks 10,560 vectors over 96 parameter cases; it is not
an exhaustive global numerical optimization. The Riccati identities use
symbolic algebra, the Gamma checks use 70 decimal digits, and the frozen-pair
counterexample has a fully rational interval certificate.

Provenance
The attached v29 source exactly matches the latest located historical v29.
The v27-to-v29 MDS diff contains only explanatory remark changes. No later
numbered version was found in the exact-name search; private or renamed
copies are outside that claim. The report is a separate audit and extension
note, and the supplied v29 manuscript was not changed.
