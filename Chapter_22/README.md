# Chapter 22: Anomaly Detection

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Use Python 3.14.11 in a virtual environment. Install with `python -m pip install -r requirements.txt`. Run `python anomaly_project.py` in this folder. Run `python -m unittest discover -v` for automated checks. The notebook uses the same project module. Open it in Jupyter or VS Code from this folder. The reference outputs reflect the pinned versions; numerical results can vary slightly by platform.
Dataset: original synthetic examples with known simulation outcomes used only for evaluation. No actual equipment measurements.

## Interpreting the headline numbers

Average precision is now reported beside ROC AUC (its no-skill baseline is
the prevalence, 0.10). ROC AUC makes the methods look almost identical
(0.978 / 0.982 / 1.000), but average precision separates them: max |z| 0.868,
isolation forest 0.718, LOF 1.000. The isolation forest's F1 edge over LOF
(0.870 vs 0.851) comes from one fewer false positive at the calibrated
threshold (6 vs 7), not from better ranking — its ranking is the weakest.
For rare-event detection, report a precision-recall summary, not ROC AUC
alone.

The test set is 10% anomalies, which flatters precision. The program prints
a prevalence transfer holding each method's sensitivity and specificity
fixed: at 1% prevalence precision falls to about 0.20-0.23, and at 0.1% to
about 0.023-0.029 — roughly 34-43 alerts per true anomaly. Worked check for
the isolation forest at 0.1%: sensitivity 1, false-positive rate 6/180, so
precision = 0.001 / (0.001 + (6/180)*0.999) = about 0.029. A 95th-percentile
calibration threshold means about a 5% false-alarm rate by design; choose
the percentile from an alert budget at the operational prevalence, not by
habit. See Chapters 17 and 41 for the same base-rate arithmetic.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: anomaly_project.py matched its reference output exactly. Unit-test discovery ran 6 tests, all passed (see test_results.txt). The notebook chapter_22.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

Earlier record, superseded by the paragraph above: This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. On 1 January 2027 average precision and the prevalence transfer were added, the reference output and anomaly_comparison.csv were regenerated, and test discovery now runs 6 tests; see the correction in validation_python_3.14.11.txt.

## Reading the results (added 1 January 2027)

- The thresholds come from 100 calibration points, so the 95th percentile rests on about five points in the tail. The rates are small-sample estimates: isolation-forest false-positive rate 6/180 (95% Wilson interval about 0.015–0.071), its recall 20/20 (about 0.84–1.00), and max-|z| recall 16/20 (about 0.58–0.92). The test anomalies are one easy type (a shifted sensor_b).
- Running anomaly_project.py rewrites these tracked files with freshly computed values: anomaly_comparison.csv, normal_calibration.csv, normal_training.csv, synthetic_test.csv. Treat them as outputs, not inputs.
- The alert thresholds are the 95th percentile of each detector's calibration scores, not the detectors' own predict() cut-offs, so settings such as contamination do not affect these results. The test anomalies are one easy type: sensor_b shifted up or down by 2.5.
