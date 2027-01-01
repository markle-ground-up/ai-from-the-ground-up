# AI from the Ground Up — Chapter 36

Original educational project; no network access, paid service or API key required. All data are fictional.

Book target: Python 3.14.11. Reference runs and unit tests were executed on Python 3.12.16. See the dated Linux validation record below.

Extract the ZIP into its own folder. Open PowerShell or VS Code in that folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe edge_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional when using the explicit interpreter path. For Jupyter, install ipykernel into your environment and select the correct kernel before opening the companion notebook. Compare the output with reference_run.txt.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: edge_project.py matched its reference output exactly; extension_project.py matched its reference output exactly. Unit-test discovery ran 6 tests, all passed (see test_results.txt). The notebook Chapter_36_Experiment.ipynb ran top to bottom without errors. The code uses only the Python standard library. See validation_python_3.14.11.txt for the dated history.

## Investigate with code (Section 36.5)

    python extension_project.py
    python -m unittest test_extension -v

Standard library only. The book's table on this section is the output in reference_extension_run.txt (Python 3.14.11, Linux, 30 December 2026). Data are synthetic or fictional.

## Reading the results (added 1 January 2027)

- Traffic is payload only (devices × rate × payload × seconds); real messages add protocol and transport overhead per message, which can be several times a small payload.
- The worksheet's Hybrid latency of 35 ms is an illustrative value; edge_project.py computes only the Local (15 ms) and Remote (87 ms) cases. The extension uses a 100 ms deadline, while the worksheet's requirement is 50 ms: no simulated request in the extension meets 50 ms, because its latency floor is above 50 ms.
