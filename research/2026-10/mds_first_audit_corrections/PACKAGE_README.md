# First-audit correction package

The localized corrections were squash-merged in PR #3 at commit `32a82e03a6ad78331635e465a42c91308eaeafcd`.

`repository/` contains the corrected manuscript sources, locally rebuilt PDFs, matching local source/PDF manifest, frozen v30, validation scripts, and repository documentation. Both manuscript sources match the merged GitHub versions. PDF bytes can differ across TeX installations; these are not claimed byte-identical to the GitHub-runner builds.

`revision/` contains the correction validation record, local test/build/check logs, reviewed textual changes, and merge/CI metadata. The textual patch excludes binary PDFs and the environment-specific PDF manifest. Apply it only to the stated baseline; rebuild PDFs and their manifest with `make pdf`.

The principal theorem statements and proofs and the v30 archive are preserved. Only the six documented supporting Paper II statement environments change. This correction pass is not the separate deeper audits or a Lean certification.
