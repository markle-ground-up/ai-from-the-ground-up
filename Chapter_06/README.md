# Chapter 6 companion: Exploring Data with NumPy and pandas

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Python 3.12.16, NumPy 2.3.5 and pandas 2.2.3 were tested locally.

1. Open the extracted folder in a terminal with your selected Python environment active.
2. Install dependencies: python -m pip install -r requirements.txt
3. Run python explore_data.py and compare to reference_run.txt.
4. Run python -m unittest -v.
5. Optionally open explore_data.ipynb in Jupyter or VS Code, choose the installed environment and run the cells.

equipment_samples.csv is the synthetic dataset from Chapter 4. motor_readings.csv is a new synthetic 48-row dataset. Its deterministic generator is provided in generate_dataset.py; running it overwrites the supplied larger CSV, so use a copy for experimentation. There are no actual sensor measurements or external data sources.

The program creates predictions.csv, rejected.csv and motor_summary.csv in this folder. Reference copies are supplied. No model is trained; the formula is fixed.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: explore_data.py matched its reference output apart from environment lines or floating-point rounding. Unit-test discovery ran 6 tests, all passed (see test_results.txt). The notebook explore_data.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.
