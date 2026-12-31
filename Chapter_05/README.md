# Chapter 5 companion: Mathematical Foundations for AI

**Target configuration:** standard CPython 3.14.11. The programs, tests and notebooks in this folder were validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

No third-party Python packages are needed. The examples use synthetic teaching observations, not real equipment readings.

1. Open a terminal in this folder.
2. Run `python math_foundations.py` (tested with Python 3.12).
3. Compare the results to reference_run.txt.
4. Run `python -m unittest -v` to verify the seven automated tests.
5. Open zscore_simulator.html in a browser; it works without a server or internet connection. Move the sliders to explore standardized distance.

The three-row teaching dataset is represented directly in the Python file and is intentionally different from Chapter 4's larger CSV. The z-score simulator uses a separate illustrative reference mean and standard deviation.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.
