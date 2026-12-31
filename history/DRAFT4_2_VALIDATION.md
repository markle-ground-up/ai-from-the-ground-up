# Companion v5.2: validation for Draft 4.2

Date: 30 December 2026. Environment: Linux x86-64, CPython 3.14.11; NumPy 2.3.5, pandas 2.3.3, scikit-learn 1.8.0, Matplotlib 3.10.8, seaborn 0.13.2, threadpoolctl 3.6.0.

## Measured
- check_platform.py on all chapters: 107 checks, 0 failed (Chapter 25 skipped: separate framework environments).
- Outputs identical to the reference files except the expected cases: Chapter 3 and Chapter 34 parallel timings; Chapter 6 pandas version line; Chapters 21 and 27 last-digit floating-point differences; Chapter 45 MLP scores (selected model and test results unchanged).
- New extension programs (Chapters 35–48): 14 programs ran; 29 of 29 new tests passed; outputs match reference_extension_run.txt.
- Chapter 45 with the corrected requirements.txt, installed into a fresh Python 3.14.11 environment: pip check clean; program and tests pass.
- Every pinned package has Python 3.14 wheels for Windows x64 and macOS arm64 (checked on PyPI; seaborn and threadpoolctl are pure Python).

## Not yet tested
- Maker Pi RP2040 upload, timing and serial output (compile records only).
- Windows and macOS runs, VS Code and hosted notebooks. Use Hardware_and_Platform_Test_Plans.pdf.
