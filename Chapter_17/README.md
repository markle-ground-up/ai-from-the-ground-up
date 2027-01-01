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

## Reading the results (added 1 January 2027)

- At threshold 0.5, precision and recall are both 14/20; their 95% Wilson intervals are about 0.48–0.86, so with 20 positives they are rough estimates.
- In the classification report, "macro avg" is the unweighted mean over the two classes (0.81) and "weighted avg" weights by class size (0.88); for a single-label problem the micro average equals accuracy. The same averages apply to the 10-class matrices of Chapters 15 and 16.
- Precision is not monotonic in the threshold here (0.362 at 0.3, 0.700 at 0.5, 0.667 at 0.7). The scores are ranking scores, not calibrated probabilities; check calibration (for example with a reliability plot or Brier score) before reading a score of 0.7 as a 70% chance.
- Running classification_metrics.py rewrites these tracked files with freshly computed values: inspection_scores.csv, pr_points.csv, roc_points.csv, threshold_metrics.csv. Treat them as outputs, not inputs.
- The three thresholds are compared and reported on the same 100 rows. Choosing a threshold should use a separate validation set and the cost of each error; recall falls from 0.70 to 0.30 between 0.5 and 0.7, so a finer grid would be needed.
- pr_points.csv has no threshold column, and its last row (precision 1.0, recall 0.0) is scikit-learn's end point, not a real threshold. roc_points.csv starts with threshold inf, which some CSV readers do not parse as a number.
