# Companion v5.11 (Draft 5.7): validation

30 December 2026. Independent check of Codex's companion v5.10 (Draft 5.6); v5.11 changes only this record, the README version line and the test plan PDF. No program, notebook or data file changed.

## Linux, CPython 3.14.11 (the book target)
- check_platform.py: 62 programs (55 exact, 4 environment or rounding only, 3 expected differences, 0 unexpected); 46 unit-test suites, 205 tests, 0 failed, 1 skipped (Chapter 25, separate framework environments).
- Cumulative_Project: all nine snapshots reproduce reference_output.json exactly; advanced_studies.py reproduces advanced_reference_output.json exactly; 9 checkpoint tests and 6 advanced-study tests pass. All nine test names cited in CHECKPOINT_MAP.md exist.
- Chapter 45 rerun with max_iter=5000: MLP CV macro F1 0.7676 (alpha 0.1) and 0.8254 (alpha 1.0); logistic regression (C=0.1) still selected; test macro F1 0.8249, as stated in the book.
- Doxygen 1.9.8 (Doxyfile in this folder): 0 warnings.

## Not tested
macOS; hosted notebooks; GPUs; live local LLMs; board timing jitter and stress. No new hardware results are claimed.
