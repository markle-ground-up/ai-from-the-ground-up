# Chapter 4 — Essential Python for AI

**Target configuration:** standard CPython 3.14.11. The programs, tests and notebooks in this folder were validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.
Original simulated equipment dataset; no real measurements. This is a fixed illustrative prediction rule (not trained, not appropriate for actual equipment decisions).
Use Python 3.14.11; previously tested in Python 3.12.16. No third-party dependencies. From this folder:
  python temperature_predictor.py
  python -m unittest -v
Open temperature_predictor.ipynb in a compatible notebook environment and run its cells in order from this folder. Its code cells were checked in a local Python process; a notebook UI/cloud setup was not tested.
The program produces predictions.csv; reference_predictions.csv and reference_run.txt are the tested output. The input includes deliberately invalid examples; valid rows are accepted and rejected line numbers/reasons are reported. CSV output is overwritten on repeated runs. Keep the original dataset intact and use a copy for experiments.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.
