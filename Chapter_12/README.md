# Chapter 12 companion

**Target configuration:** standard CPython 3.14.11. The programs, tests and notebooks in this folder were validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Synthetic teaching data only. Python 3.12.16 with NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0 tested locally.

Extract and open this folder, activate your Python environment, run python -m pip install -r requirements.txt, then python evaluate_regression.py and python -m unittest -v. The notebook uses the same module. The predefined comparison selects by validation MAE and evaluates only the selected model on the reserved test set.

Compare reference_run.txt and generated CSVs. Other environments and graphical notebook interfaces not independently tested.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.
