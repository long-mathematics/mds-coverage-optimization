PYTHON ?= python3
.PHONY: pdf test check archive clean
pdf:
	$(PYTHON) scripts/build_pdfs.py

test:
	mkdir -p build/checks
	$(PYTHON) scripts/exact_certificates.py > build/checks/exact_certificates.json
	$(PYTHON) scripts/verify_identities.py > build/checks/symbolic_identities.json
	$(PYTHON) scripts/verify_numerics.py > build/checks/numerical_diagnostics.json
	$(PYTHON) scripts/verify_support_phases.py > build/checks/support_phases.json
	$(PYTHON) scripts/check_fixed_read_and_transitions.py > build/checks/fixed_read_and_transitions.json
	$(PYTHON) scripts/check_fixed_phase_certificates.py
	$(PYTHON) scripts/check_file_recovery.py
	$(PYTHON) scripts/check_short_read_budgets.py
	$(PYTHON) scripts/check_three_type_certificates.py
	$(PYTHON) scripts/check_followup_limits.py
	$(PYTHON) scripts/check_initial_window.py --repository . > build/checks/initial_window.json
	$(PYTHON) scripts/check_pair_conditioning.py > build/checks/pair_conditioning.json
	$(PYTHON) scripts/check_second_feasible.py > build/checks/second_feasible.json
	$(PYTHON) scripts/check_two_surplus_support.py > build/checks/two_surplus_support.txt
	$(PYTHON) scripts/check_expected_count_threshold_two.py > build/checks/expected_count_threshold_two.txt
	$(PYTHON) scripts/check_risk_results.py > build/checks/risk_results.json
	$(PYTHON) scripts/check_gamma_results.py > build/checks/gamma_results.json
	$(PYTHON) scripts/test_audit_regressions.py
	$(PYTHON) scripts/validate_repository.py --sources-only

check:
	$(PYTHON) scripts/validate_repository.py
	$(PYTHON) scripts/build_pdfs.py --check

archive:
	mkdir -p build/archive
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build/archive archive/v30/nonuniform_coverage_theorem_notes_v30.tex

clean:
	rm -rf build
