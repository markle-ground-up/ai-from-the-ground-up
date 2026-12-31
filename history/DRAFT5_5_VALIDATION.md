# Companion v5.9 (Draft 5.5): validation

30 December 2026. Based on Codex's companion v5.8 (Draft 5.4). Linux, CPython 3.14.11 (the book target).

## Results
- check_platform.py: 62 programs (55 exact, 4 environment or rounding only, 3 expected differences, 0 unexpected); 46 unit-test suites, 205 tests, 0 failed, 1 skipped (Chapter 25, separate framework environments).
- Cumulative_Project: all nine snapshots reproduce reference_output.json exactly; advanced_studies.py reproduces advanced_reference_output.json exactly; 9 acceptance tests and 6 advanced-study tests pass.
- Doxygen 1.9.8 (Doxyfile in this folder): all source files documented, 0 warnings.

## Change in this version
- check_platform.py, Chapter 3 benchmark: the "Logical CPUs allowed" line (printed only on Linux) and "Requested limit not confirmed" notices are now optional, and the BLAS thread limit the computer reports may differ. Matrix sizes, requested thread counts, row count and all other text must still match. Before this change, Chapter 3 was reported as an UNEXPECTED DIFFERENCE on Windows and macOS and on computers with fewer cores than the reference machine. test_platform_checker.py now has 9 tests, including these cases.

## Not tested
macOS; hosted notebooks; GPUs; live local LLMs; board timing jitter and stress. No new hardware results are claimed.
