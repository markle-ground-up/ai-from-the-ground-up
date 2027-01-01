# Chapter 4 — Essential Python for AI

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.
Original simulated equipment dataset; no real measurements. This is a fixed illustrative prediction rule (not trained, not appropriate for actual equipment decisions).
Use Python 3.14.11; previously tested in Python 3.12.16. No third-party dependencies. From this folder:
  python temperature_predictor.py
  python -m unittest -v
Open temperature_predictor.ipynb in a compatible notebook environment and run its cells in order from this folder. Its code cells were checked in a local Python process; a notebook UI/cloud setup was not tested.
The program produces predictions.csv; reference_predictions.csv and reference_run.txt are the tested output. The input includes deliberately invalid examples; valid rows are accepted and rejected line numbers/reasons are reported. CSV output is overwritten on repeated runs. Keep the original dataset intact and use a copy for experiments.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: temperature_predictor.py matched its reference output exactly. Unit-test discovery ran 5 tests, all passed (see test_results.txt). The notebook temperature_predictor.ipynb ran top to bottom without errors. The code uses only the Python standard library. See validation_python_3.14.11.txt for the dated history.

## Known limits of the printed program (added 1 January 2027)

temperature_predictor.py is printed in the book, so it is left as printed. Its checks stop at the file boundary: `predict_temperature` and `mean_absolute_error` do not reject NaN or infinite values, no plausible temperature range is enforced, the file is read as `utf-8` (a byte-order mark in the header makes the header check fail), rows with extra fields are accepted, and `predictions.csv` is written with the csv module's default CRLF line endings on every platform and to the current working directory, so run the program from this folder; the file differs from the LF copy reference_predictions.csv in line endings only. Adding these checks is a good exercise.

## Reading the results (added 1 January 2027)

- Read the MAE of 0.8125 °C against a baseline: predicting the mean of the eight accepted temperatures for every row gives an MAE of about 10.94 °C. The largest single error of the rule is 1.5 °C.
