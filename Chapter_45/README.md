# AI from the Ground Up — Chapter 45

Original educational project; no network access, paid service or API key required. All data are fictional.

Book target: Python 3.14.11. Reference runs and unit tests were executed on Python 3.12.16. See the dated Linux validation record below.

Extract the ZIP into its own folder. Open PowerShell or VS Code in that folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe ml_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional when using the explicit interpreter path. For Jupyter, install ipykernel into your environment and select the correct kernel before opening the companion notebook. Compare the output with reference_run.txt. 

Install the requirements before running: .\.venv\Scripts\python.exe -m pip install -r requirements.txt. The reference run used NumPy 2.3.5, pandas 2.2.3 and scikit-learn 1.8.0 on Python 3.12.16 (pins kept in requirements_reference_3.12.txt). requirements.txt now pins pandas 2.3.3, because pandas 2.2.3 has no Python 3.14 wheels; the folder passed on Python 3.14.11 with these pins. Some MLP fits reached their iteration limit. See run_warnings.txt; do not suppress warnings when interpreting results.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: ml_project.py differed only in MLP validation score fields only, as expected; extension_project.py matched its reference output exactly. Unit-test discovery ran 4 tests, all passed (see test_results.txt). The notebook Chapter_45_Experiment.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Note on scikit-learn versions (added 1 January 2027)

The grid search tunes `model__C` for LogisticRegression. That is correct for the pinned scikit-learn 1.8.0. In scikit-learn 1.10 `C` is deprecated (to be removed in 1.14) in favour of `alpha`, equivalent to `1/C`, so with 1.10 or later the grid would use `model__alpha` with the values 10, 1 and 0.1.

## Investigate with code (Section 45.5)

    python extension_project.py
    python -m unittest test_extension -v

Standard library only. The book's table on this section is the output in reference_extension_run.txt (Python 3.14.11, Linux, 30 December 2026). Data are synthetic or fictional.

Note (added 1 January 2027): the program now also prints each candidate's fold-to-fold spread and the top-two margin. The MLP scores depend slightly on the machine and library build, so the MLP fold lines in reference_run.txt (from a Linux run on 1 January 2027) need not match the MLP rows above them, which are the author's reference run printed in Section 45.3.

## Reading the results (added 1 January 2027)

- extension_project.py uses the 99 correct out of 120 from the confusion matrix [[48, 8], [13, 51]] as fixed numbers; if ml_project.py's results change, update them. The bootstrap is of test accuracy, while the chapter's headline metric is macro F1.
