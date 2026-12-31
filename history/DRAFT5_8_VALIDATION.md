# Companion v5.12 (Draft 5.8): release validation

30 December 2026. This editorial revision uses Draft 5.7/companion v5.11 as its baseline. No student program, sketch, notebook or data file was changed. The README and platform test plan now identify this release.

## New local Linux run (CPython 3.12.16)
- NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0, Matplotlib 3.10.8. This is the earlier reference runtime, not the primary student runtime.
- check_platform.py: 62 programs ran: 58 exact, 2 environment/rounding differences, 2 expected timing differences, 0 unexpected differences, 0 failed runs.
- 46 unit-test suites; 205 tests passed. Chapter 25 was skipped because its independent framework environments are required. The cumulative project's shared suite ran.
- Raw CSV, output comparisons and complete checker stdout are in review/draft5_8/.
- The program, sketch, notebook and data files are byte-for-byte unchanged from v5.11.

## Existing evidence retained, not repeated in this turn
- Draft 5.7: Python 3.14.11 Linux run, 62 programs, 205 tests, no unexpected differences; all nine IEMS snapshots and six advanced studies reproduced. Doxygen reported zero warnings. See DRAFT5_7_VALIDATION.md.
- Author: Windows 11, VS Code and notebook checks; four Maker Pi RP2040 sketches tested on physical hardware including revised FreeRTOS; earlier compiler and timing records retained.
- No new board results, framework benchmarks, Python 3.14.11 run, Doxygen generation or hosted notebook tests are claimed for Draft 5.8.

## Still open
macOS, hosted notebooks, optional live local language models, GPUs, board timing jitter and stress, rights clearance, distribution license and final production layout. External reference/version claims await separate verification.
