# Chapter 10 companion

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Synthetic teaching data only. Python 3.12.16 with NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0 tested locally.

Extract and open this folder, activate your Python environment, run python -m pip install -r requirements.txt, then python simple_regression.py and python -m unittest -v. The notebook uses the same module. slope_simulator.html demonstrates the least-squares objective offline.

Compare reference_run.txt and generated CSVs. Other environments and graphical notebook interfaces not independently tested.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: simple_regression.py matched its reference output exactly. Unit-test discovery ran 5 tests, all passed (see test_results.txt). The notebook worked_project.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.
