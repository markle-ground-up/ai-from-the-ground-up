# Chapter 7 companion: Data Visualization

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

All 48 motor records are synthetic (from Chapter 6). No external readings or real-world performance claims are made.

- Open this extracted folder in your selected Python environment.
- Install dependencies with `python -m pip install -r requirements.txt`.
- Run `python visualize_data.py` to generate eight figures in the figures folder.
- Run `python -m unittest -v` to verify the numerical data and rendering checks.
- Open `visualize_data.ipynb` in Jupyter or VS Code and select the environment with these packages installed.
- Use a copy of the folder when changing the dataset generator because it overwrites motor_readings.csv.

Tested with Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, Matplotlib 3.10.8 and Seaborn 0.13.2. The box plot test produces a pending-deprecation warning from the Seaborn/Matplotlib interface, but renders successfully. Other versions and hosted notebook environments were not tested.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: visualize_data.py matched its reference output exactly. Unit-test discovery ran 6 tests, all passed (see test_results.txt). The notebook visualize_data.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, Matplotlib, seaborn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.
