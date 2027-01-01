# Chapter 9 companion: Feature Scaling, Selection and Engineering

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

All motor data are synthetic. The four additional numerical columns are generated deterministically from existing synthetic variables; repeat_index is only for the partition. No predictive model is fitted.

1. Extract the folder and select your Python environment.
2. Install the tested packages: python -m pip install -r requirements.txt
3. Run python feature_project.py and compare reference_run.txt.
4. Run python -m unittest -v.
5. Open feature_project.ipynb in Jupyter or VS Code using this environment.

The fourth repeat per motor/load group is held out. Numeric scaling, variance filtering, and category encoding use training data only. The output CSVs contain six transformed feature columns plus reading_id and observed_temp_c for traceability. The latter two columns are NOT model input features.

Tested locally with Python 3.12.16, NumPy 2.3.5, pandas 2.2.3 and scikit-learn 1.8.0. Other environments were not independently tested.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: feature_project.py matched its reference output exactly. Unit-test discovery ran 8 tests, all passed (see test_results.txt). The notebook feature_project.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- The engineered features are fixed functions of the generating variables (for example speed depends on load and on the repeat), and the split holds out one repeat. So the test checks a new repeat of the same motors and loads, not new motors. The speed–load correlation of about 0.997 means one of them adds little.
- train_features.csv and test_features.csv keep reading_id and the target column observed_temp_c for inspection. Drop both before using them as model inputs, or the target leaks into the features.
- Running feature_project.py rewrites these tracked files with freshly computed values: extended_motor_readings.csv, test_features.csv, train_features.csv. Treat them as outputs, not inputs.
- Feature selection here is only VarianceThreshold(0), which removes the constant supply_rating_v. It does not remove the near-duplicate speed (correlation about 0.997 with load), and variance thresholds depend on the units of each feature.
- All three motor indicator columns are kept. That is fine for scaled or regularized models, but with an intercept in plain linear regression one column is redundant (the dummy-variable trap). `handle_unknown="ignore"` turns an unseen motor into an all-zero row, which the model then treats like a baseline motor.
