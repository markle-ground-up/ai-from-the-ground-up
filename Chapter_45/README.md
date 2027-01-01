# AI from the Ground Up — Chapter 45

Original educational project; no network access, paid service or API key required. All data are fictional.

Book target: Python 3.14.11. Reference runs and unit tests were executed on Python 3.12.16. See the dated Linux validation record below; confirm your intended platform before publication.

Extract the ZIP into its own folder. Open PowerShell or VS Code in that folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe ml_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional when using the explicit interpreter path. For Jupyter, install ipykernel into your environment and select the correct kernel before opening the companion notebook. Compare the output with reference_run.txt. 

Install the requirements before running: .\.venv\Scripts\python.exe -m pip install -r requirements.txt. The reference run used NumPy 2.3.5, pandas 2.2.3 and scikit-learn 1.8.0 on Python 3.12.16 (pins kept in requirements_reference_3.12.txt). requirements.txt now pins pandas 2.3.3, because pandas 2.2.3 has no Python 3.14 wheels; the folder passed on Python 3.14.11 with these pins. Some MLP fits reached their iteration limit. See run_warnings.txt; do not suppress warnings when interpreting results.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.

## Note on scikit-learn versions (added 1 January 2027)

The grid search tunes `model__C` for LogisticRegression. That is correct for the pinned scikit-learn 1.8.0. In scikit-learn 1.10 `C` is deprecated (to be removed in 1.14) in favour of `alpha`, equivalent to `1/C`, so with 1.10 or later the grid would use `model__alpha` with the values 10, 1 and 0.1.

## Investigate with code (Section 45.5)

    python extension_project.py
    python -m unittest test_extension -v

Standard library only. The book's table on this section is the output in reference_extension_run.txt (Python 3.14.11, Linux, 30 December 2026). Data are synthetic or fictional.
