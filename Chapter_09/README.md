# Chapter 9 companion: Feature Scaling, Selection and Engineering

**Target configuration:** standard CPython 3.14.11. The programs, tests and notebooks in this folder were validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

All motor data are synthetic. The four additional numerical columns are generated deterministically from existing synthetic variables; repeat_index is only for the partition. No predictive model is fitted.

1. Extract the folder and select your Python environment.
2. Install the tested packages: python -m pip install -r requirements.txt
3. Run python feature_project.py and compare reference_run.txt.
4. Run python -m unittest -v.
5. Open feature_project.ipynb in Jupyter or VS Code using this environment.

The fourth repeat per motor/load group is held out. Numeric scaling, variance filtering, and category encoding use training data only. The output CSVs contain six transformed feature columns plus reading_id and observed_temp_c for traceability. The latter two columns are NOT model input features.

Tested locally with Python 3.12.16, NumPy 2.3.5, pandas 2.2.3 and scikit-learn 1.8.0. Other environments were not independently tested.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.
