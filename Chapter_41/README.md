# AI from the Ground Up — Chapter 41

Original educational project; no network access, paid service or API key required. All data are fictional.

Book target: Python 3.14.11. Standard library only; no third-party packages are required. See the dated validation record below.

Extract the ZIP into its own folder. Open PowerShell or VS Code in that folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe detection_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional when using the explicit interpreter path. For Jupyter, install ipykernel into your environment and select the correct kernel before opening the companion notebook. Compare the output with reference_run.txt.

## What the main experiment shows

`detection_project.py` sweeps every distinct validation score as a candidate
threshold (2, 3, 4, 5, 6, 8) and selects the lowest-cost one, where cost is
FP + 3*FN. Threshold 3 wins on validation (cost 3), ahead of the trivial
alert-all baseline (cost 4) and alert-none (cost 12), which are printed beside
the selected policy on both validation and test data. An earlier version tried
only 3.5/4.5/5.5 around the training midpoint; that grid missed threshold 3,
and its winner (3.5, validation cost 6) was worse than alerting on everything.
Always sweep the observed scores, and always check trivial baselines.

Treat the numbers as a hand-checkable illustration, not a stable estimate:
train and validation have 8 rows each and test has 10, training scores are
perfectly separable while validation/test overlap, and on the tiny test set
the selected threshold (cost 7) does not beat alert-all (cost 6). One
relabelled row can change the selected threshold.

The main experiment's prevalence is 50% (train/validation) and 40% (test), far
above rare-event settings. The program therefore ends with a prevalence
transfer: holding the selected detector's test sensitivity (0.75) and
specificity (1/3) fixed, precision falls from 0.429 at 40% prevalence to
0.056 at 5%, 0.011 at 1% and 0.001 at 0.1% — about 1 true event per 89 alerts
at 1%. That is the bridge to the base-rate extension below, where a much
better detector (sensitivity 0.90, specificity 0.95) still falls to 0.154
precision at 1% prevalence. Choose thresholds at a stated operational
prevalence and alert-review capacity, not only at the sample prevalence.

## Validation status (29 December 2026; rerun 30 December 2026; corrected 1 January 2027)

This folder was run on the book target, Python 3.14.11. See
validation_python_3.14.11.txt for the exact results, including the
1 January 2027 correction: threshold sweep, baselines and prevalence transfer
added, `rates()` input validation added, reference output regenerated, and
test discovery now runs 7 tests (the earlier record said 2 and omitted the
extension tests).

## Investigate with code (Section 41.5)

    python extension_project.py
    python -m unittest test_extension -v

Standard library only. The book's table on this section is the output in reference_extension_run.txt (Python 3.14.11, Linux, 30 December 2026). Data are synthetic or fictional.
