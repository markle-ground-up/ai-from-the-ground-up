# Chapter 13: Logistic regression

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Use Python 3.14.11 and a virtual environment. Install packages with `python -m pip install -r requirements.txt`. Run `python logistic_project.py` from this folder. Run `python -m unittest discover -v` for checks. The notebook uses the same project module. Open it in an environment with Jupyter installed. The reference output records the fixed-seed run. Results may vary with library versions.
Dataset: synthetic original data, not actual equipment readings.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: logistic_project.py matched its reference output exactly. Unit-test discovery ran 5 tests, all passed (see test_results.txt). The notebook chapter_13.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Note on scikit-learn versions (added 1 January 2027)

The program uses `LogisticRegression(C=1, max_iter=1000)`, as printed in Section 13.6. That is correct for the pinned scikit-learn 1.8.0. In scikit-learn 1.10 the `C` parameter is deprecated (to be removed in 1.14) in favour of `alpha`, with `alpha` equivalent to `1/C`; with 1.10 or later you will see a deprecation warning, and `LogisticRegression(alpha=1, max_iter=1000)` is the replacement. See the version-specific API pages on scikit-learn.org and Chapter 2's advice on reading them.

## Reading the results (added 1 January 2027)

- Read the test accuracy 0.700 against the majority-class baseline 0.533 (32 of 60 test rows are class 0). At the 0.5 threshold, precision is 0.727, recall 0.571 and F1 0.640; the ROC AUC is 0.795. The classes are nearly balanced (128 vs 112), so accuracy is not badly misleading here, but the threshold and the metric should match the cost of each error.
- The weights 0.802 and 1.039 are per standard deviation of the scaled inputs. In raw units they are about 0.0348 per load percentage point and 1.19 per mm/s of vibration (odds ratios about 1.42 per 10 load points and 3.30 per mm/s). The data were generated from a logistic model with coefficients 0.035 and 1.15, so the model is correctly specified by construction.
- Running logistic_project.py rewrites these tracked files with freshly computed values: synthetic_inspection.csv, test_predictions.csv, train_predictions.csv. Treat them as outputs, not inputs.
