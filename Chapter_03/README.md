# Chapter 3 — Revised CPU benchmark

**Target configuration:** standard CPython 3.14.11. The programs, tests and notebooks in this folder were validated on Linux (the Maker Pi sketch was also uploaded and tested by the author; see the two 133 MHz runs below); see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.
Matrix multiplication with 128, 256, 512, 1024 and 2048 square matrices, requesting BLAS thread limits of 1, 2, 4 and 8.
Use Python 3.14.11. Tested Python 3.12.16, NumPy 2.3.5, threadpoolctl 3.6.0. Install using python -m pip install -r requirements.txt and run python benchmark.py, or open benchmark.ipynb in a fresh kernel.
The script checks reported BLAS limits. These are maximum configured thread counts, not evidence of active thread count, speedup, physical cores, or processor affinity. If the limit is not confirmed, report the result as uncontrolled. Record processor model, physical cores, logical processors, OS, Python/NumPy and backend; report missing fields.
The same input arrays are reused across thread settings. Allocation and warm-ups are outside timing. Results are medians of 7 runs; all results are compared against the limit-1 result plus one independently checked high-precision dot product. The 3-array footprint excludes validation copies and library overhead.
benchmark_results.csv is your output; reference_results.csv and reference_run.txt are one cloud workspace run, not target scores. No GPU, TPU, cloud account, or extra hardware required. Avoid comparing uncontrolled measurements as equivalent. If the device is slow, omit 2048 and report the omission. Repeat the whole test for comparison.

repeat_results.csv and repeat_run.txt record a second run with the same code and configuration. Timings varied considerably in the shared workspace. Console speedup is rounded to two decimal places; a printed 0.00x indicates a small positive ratio, not zero. The CSV retains full precision.

## Optional Cytron Maker Pi RP2040 project
Open MakerPi_Matrix_Benchmark/README.md for the Arduino-Pico instructions, the .ino sketch and companion matrix kernel, blank measurement worksheet and host-kernel test result. No hardware timings are supplied; students collect their own on a physical board.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.
