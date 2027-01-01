# Chapter 13: Logistic regression

**Target configuration:** standard CPython 3.14.11. The programs, tests and notebooks in this folder were validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Use Python 3.14.11 and a virtual environment. Install packages with `python -m pip install -r requirements.txt`. Run `python logistic_project.py` from this folder. Run `python -m unittest discover -v` for checks. The notebook uses the same project module. Open it in an environment with Jupyter installed. The reference output records the fixed-seed run. Results may vary with library versions.
Dataset: synthetic original data, not actual equipment readings.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.

## Note on scikit-learn versions (added 1 January 2027)

The program uses `LogisticRegression(C=1, max_iter=1000)`, as printed in Section 13.6. That is correct for the pinned scikit-learn 1.8.0. In scikit-learn 1.10 the `C` parameter is deprecated (to be removed in 1.14) in favour of `alpha`, with `alpha` equivalent to `1/C`; with 1.10 or later you will see a deprecation warning, and `LogisticRegression(alpha=1, max_iter=1000)` is the replacement. See the version-specific API pages on scikit-learn.org and Chapter 2's advice on reading them.
