# AI from the Ground Up — Chapter 38

Original educational project; no network access, paid service or API key required. All data are fictional.

Book target: Python 3.14.11. Reference runs and unit tests were executed on Python 3.12.16. See the dated Linux validation record below.

Extract the ZIP into its own folder. Open PowerShell or VS Code in that folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe deployment_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional when using the explicit interpreter path. For Jupyter, install ipykernel into your environment and select the correct kernel before opening the companion notebook. Compare the output with reference_run.txt.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: deployment_project.py matched its reference output exactly; extension_project.py matched its reference output exactly. Unit-test discovery ran 5 tests, all passed (see test_results.txt). The notebook Chapter_38_Experiment.ipynb ran top to bottom without errors. The code uses only the Python standard library. See validation_python_3.14.11.txt for the dated history.

## Investigate with code (Section 38.5)

    python extension_project.py
    python -m unittest test_extension -v

Standard library only. The book's table on this section is the output in reference_extension_run.txt (Python 3.14.11, Linux, 30 December 2026). Data are synthetic or fictional.

Note (added 1 January 2027): `predict()` is printed in the book, so it is left as printed. It pairs features and weights with `zip`, which silently stops at the shorter list; a loader that checks the artifact (lengths, finite weights, a checksum) is the place to catch that.

## Reading the results (added 1 January 2027)

- PSI 0.80 compares two windows of only 10 values. With windows this small, PSI is noisy: in a simple simulation that draws both windows from the reference values (no real shift), PSI exceeded 0.25 in more than half of the trials. The value also depends on the 0.01 used for empty bins (about 0.73 to 1.05 for 0.02 down to 0.001).
- model.json records no units, input ranges, preprocessing, threshold, provenance or checksum, so a file with valid structure but wrong weights would load without complaint.
