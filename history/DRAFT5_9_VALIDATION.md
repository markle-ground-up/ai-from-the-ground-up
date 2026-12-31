# Draft 5.9 — companion v5.13 validation
30 December 2026. Documentation-only companion revision. Primary teaching runtime remains CPython 3.14.11.

New local Linux run on CPython 3.12.16, NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0 and Matplotlib 3.10.8:
- 62 programs: 58 exact, 2 environment/rounding differences, 2 expected timing differences, zero unexpected differences or failures.
- 46 suites, 205 passing tests. Chapter 25 skipped (separate framework environments); optional live-model and environment probes excluded.
- All 522 existing student code/data and related files compared byte-for-byte with v5.12, unchanged. The earlier physical-board measurements, target-version Linux and Windows evidence and Doxygen results remain historical; no new board, hosted notebook, framework, macOS or Doxygen run is claimed.
- Raw report and captured output: review/draft5_9/. Earlier runs remain in dated historical records.

Still open: macOS, hosted and live-model validation, GPU testing, optional board timing jitter and stress, complete rights clearance, author selection of distribution license and final typesetting. External reviewer-reported reference counts are not new companion test results.
