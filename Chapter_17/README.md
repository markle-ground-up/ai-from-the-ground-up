# Chapter 17: Confusion Matrices and Classification Metrics

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Use Python 3.14.11 in a virtual environment. Install with `python -m pip install -r requirements.txt`. Run `python classification_metrics.py` in this directory. Run `python -m unittest discover -v` for automated checks. Open the notebook in Jupyter or VS Code in the same folder. Record your software versions. Reference outputs use the pinned versions listed in requirements.txt.
Data: original synthetic teaching examples; not actual inspection measurements.

## Interpreting the headline numbers

At threshold 0.5 accuracy is 0.88, precision/recall/F1 are 0.70 and average
precision is about 0.643. Read those against their baselines, which the
program now prints: never alerting (all-negative) already scores 0.80
accuracy because prevalence is 20%, and average precision's no-skill baseline
is that prevalence, 0.20.

Precision also depends on prevalence, not only on the detector. Holding
sensitivity (0.70) and specificity (0.925) at threshold 0.5 fixed, precision
falls from 0.700 at 20% prevalence to 0.329 at 5%, 0.086 at 1% and 0.009 at
0.1%. Worked check at 1%: 0.70*0.01 / (0.70*0.01 + 0.075*0.99) = 0.007/0.08125
= about 0.086, so roughly 11 of 12 alerts would be false. Quote precision
with the prevalence it was measured at, and transfer it before applying a
detector where positives are rarer (see also Chapters 22 and 41).

The three thresholds are compared on the same 100 rows to illustrate the
definitions; that is not how to choose an operating threshold. Choose it on
validation data with an explicit cost for false alarms versus misses, then
report it once on test data (Chapter 41 does this).

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: classification_metrics.py matched its reference output exactly. Unit-test discovery ran 7 tests, all passed (see test_results.txt). The notebook chapter_17.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

Earlier record, superseded by the paragraph above: This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. On 1 January 2027 the all-negative baseline and prevalence transfer were added, the reference output was regenerated, and test discovery now runs 6 tests; see the correction in validation_python_3.14.11.txt.
