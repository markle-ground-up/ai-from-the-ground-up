# Chapter 6 companion: Exploring Data with NumPy and pandas

**Target configuration:** standard CPython 3.14.11. The programs, tests and notebooks in this folder were validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Python 3.12.16, NumPy 2.3.5 and pandas 2.2.3 were tested locally.

1. Open the extracted folder in a terminal with your selected Python environment active.
2. Install dependencies: python -m pip install -r requirements.txt
3. Run python explore_data.py and compare to reference_run.txt.
4. Run python -m unittest -v.
5. Optionally open explore_data.ipynb in Jupyter or VS Code, choose the installed environment and run the cells.

equipment_samples.csv is the synthetic dataset from Chapter 4. motor_readings.csv is a new synthetic 48-row dataset. Its deterministic generator is provided in generate_dataset.py; running it overwrites the supplied larger CSV, so use a copy for experimentation. There are no actual sensor measurements or external data sources.

The program creates predictions.csv, rejected.csv and motor_summary.csv in this folder. Reference copies are supplied. No model is trained; the formula is fixed.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.
