# AI from the Ground Up — Chapter 40

Original educational project; no network access, paid service or API key required. All data are fictional.

Book target: Python 3.14.11. Reference runs and unit tests were executed on Python 3.12.16. See the dated Linux validation record below.

Extract the ZIP into its own folder. Open PowerShell or VS Code in that folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe risk_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional when using the explicit interpreter path. For Jupyter, install ipykernel into your environment and select the correct kernel before opening the companion notebook. Compare the output with reference_run.txt.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.

## Investigate with code (Section 40.5)

    python extension_project.py
    python -m unittest test_extension -v

Standard library only. The book's table on this section is the output in reference_extension_run.txt (Python 3.14.11, Linux, 30 December 2026). Data are synthetic or fictional.

## Authorization and scope exercise (audit fix, issue #9)

Only test systems you own or have explicit written permission to test.
`authorization_project.py` practises that decision on fictional targets:
a written-authorization checklist plus in-scope vs out-of-scope checks
(named target, named action, time window, named approver; verbal
permission alone never suffices). No real system is contacted.

    python authorization_project.py
    python -m unittest discover -v

The extension no longer sums ordinal risk scores into a total. It
reports band counts and the highest residual priority, and controls may
reduce impact as well as likelihood (a restart procedure mainly reduces
impact). Reference output regenerated accordingly.
