# Chapter 10 companion

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Synthetic teaching data only. Python 3.12.16 with NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0 tested locally.

Extract and open this folder, activate your Python environment, run python -m pip install -r requirements.txt, then python simple_regression.py and python -m unittest -v. The notebook uses the same module. slope_simulator.html demonstrates the least-squares objective offline.

Compare reference_run.txt and generated CSVs. Other environments and graphical notebook interfaces not independently tested.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: simple_regression.py matched its reference output exactly. Unit-test discovery ran 5 tests, all passed (see test_results.txt). The notebook worked_project.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- The data follow temperature = 20 + 0.4 × load + motor offset + fixed repeat noise, so the fitted slope is exactly 0.4 and the residuals are structured by motor and repeat, not random. Grouping the residuals by motor shows the omitted motor variable. Train and test share every motor and load and differ only by repeat, so the test MAE 2.00 (train 1.26) measures a new repeat, not new conditions.
- Running simple_regression.py rewrites these tracked files with freshly computed values: test_predictions.csv, train_predictions.csv. Treat them as outputs, not inputs.
- The regression report has no standard errors or confidence intervals, and no leverage or residual-spread checks. Loads outside 25–100 % are extrapolation; the toy example with three points is for arithmetic, not inference.
