# Chapter 2 companion — Same problem, different tools

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux (env_probe.py was not part of that run); see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

This original example uses a synthetic SAT/GPA dataset (not student records). It is not intended for actual admissions or decisions about students. CPU execution is sufficient.

## Files
- sat_gpa.csv: 15 synthetic observations
- regression.py: script; run from the folder containing the CSV
- regression.ipynb: equivalent notebook; run cells in order
- requirements.txt: tested direct package versions (not a full cross-platform lockfile)
- regression_result.png: reference plot from the tested script
- simulator.html: offline, standalone linear regression experiment; open in a browser
- expected_results.txt: reference results; floating-point variation is possible

## Local setup (Python 3.14.11)
From this folder, create a virtual environment:
Windows: `py -3.14 -m venv .venv`
macOS/Linux: `python3.14 -m venv .venv`

Use the environment interpreter directly; no PowerShell policy adjustment is required.
Windows:
```
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe regression.py
```
macOS/Linux:
```
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python regression.py
```
To run notebooks, install ipykernel and select that environment in VS Code, or install and run JupyterLab in the same environment. The chapter explains all routes. If using a hosted classroom notebook, use the service through approved access, upload the notebook and the CSV to its working folder, verify the versions and run all cells. Hosted resources can change and are not required for this example.

Tested: original Python script and the notebook code cells executed sequentially on Python 3.12.16, direct dependency versions in requirements_reference_3.12.txt. Actual Windows, macOS, VS Code, JupyterLab and Colab interfaces were not exercised. No external dataset or saved model is required.

## Virtual environment exercise
Run env_probe.py with two fresh environments, installing NumPy in only one. Compare interpreter paths and import results. See Chapter 2. The script was tested with the available Python 3.12 base and a fresh empty venv; Windows 3.14.11 has not been tested here.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: regression.py matched its reference output apart from environment lines or floating-point rounding. This folder has no unit tests. The notebook regression.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn, Matplotlib; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- The test set is 3 rows (a 12/3 split of 15 rows), so the printed RMSE 0.0442 and R² 0.9956 are one favourable draw. Over 200 different 12/3 splits the median test RMSE is about 0.091 (range about 0.013–0.181), and leave-one-out cross-validation gives RMSE about 0.089. Quote a cross-validated figure, not one 3-row test.
- The fitted line is only meaningful inside the SAT range of the data (900–1600 here). Just beyond it, it would predict a GPA of 4.0 at a SAT of about 1628 and a negative GPA below about 141: a straight line does not know that GPA is capped.
- There is no unit-test file in this folder; the checks are the printed values in expected_results.txt. The script prints an `Interpreter:` line that expected_results.txt does not contain; it is an environment line and is ignored when comparing.
- The simulator shows the held-out error while you move the sliders. Use it to see how the error responds, not to tune the line to the test points: that is fitting to the test set.
- Running regression.py rewrites these tracked files with freshly computed values: regression_result.png. Treat them as outputs, not inputs.
