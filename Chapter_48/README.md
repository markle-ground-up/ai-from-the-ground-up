# AI from the Ground Up — Chapter 48

Original educational project; no network access, paid service or API key required. All data are fictional.

Book target: Python 3.14.11. Reference runs and unit tests were executed on Python 3.12.16. See the dated Linux validation record below.

Extract the ZIP into its own folder. Open PowerShell or VS Code in that folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe security_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional when using the explicit interpreter path. For Jupyter, install ipykernel into your environment and select the correct kernel before opening the companion notebook. Compare the output with reference_run.txt.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: security_project.py matched its reference output exactly; extension_project.py matched its reference output exactly. Unit-test discovery ran 4 tests, all passed (see test_results.txt). The notebook Chapter_48_Experiment.ipynb ran top to bottom without errors. The code uses only the Python standard library. See validation_python_3.14.11.txt for the dated history.

## Investigate with code (Section 48.5)

    python extension_project.py
    python -m unittest test_extension -v

Standard library only. The book's table on this section is the output in reference_extension_run.txt (Python 3.14.11, Linux, 30 December 2026). Data are synthetic or fictional.

Note (added 1 January 2027): `request()` is printed in the book, so it is left as printed. It trusts the caller's role string (no authentication or audit log), matches roles and actions exactly and case-sensitively, and raises `TypeError` for an unhashable role such as a list. extension_project.py now tests this real `request()` rather than a copy of the policy, so changing the policy changes the extension's result.

## Reading the results (added 1 January 2027)

- The extension reports one mismatch count; it does not separate false allows (unauthorised releases) from false denies, which the worksheet says should be reported separately and weighted differently.
