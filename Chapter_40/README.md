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

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: risk_project.py matched its reference output exactly; extension_project.py matched its reference output exactly; authorization_project.py matched its reference output exactly; extension_further.py matched its reference output exactly. Unit-test discovery ran 11 tests, all passed (see test_results.txt). The notebook Chapter_40_Experiment.ipynb ran top to bottom without errors. The code uses only the Python standard library. See validation_python_3.14.11.txt for the dated history.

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

`check_scope` fails closed: a missing field, a day given as text, or a malformed authorization returns "malformed request" or "malformed authorization", never a crash and never "in scope" (added 1 January 2027; see test_authorization.py).

## Investigate further: impact as well as likelihood (added 1 January 2027)

`extension_project.py` is unchanged and still prints the book's Section 40.5 table, including the totals 21 and 12, which the book describes as a ranking aid, not a measured reduction in harm. `extension_further.py` is a worked answer to that section's "Investigate further" prompt: a control may lower impact as well as likelihood (a restart procedure mainly lowers impact), and instead of summing ordinal scores it reports how many risks fall in each band and the highest residual priority.

    python extension_further.py
    python -m unittest test_extension_further -v

Compare the output with reference_extension_further_run.txt.

## Reading the results (added 1 January 2027)

- The band cut-offs in extension_further.py (6 and above high, 3–5 medium, below 3 low) are teaching choices; with 1–3 ratings the only possible scores are 1, 2, 3, 4, 6 and 9.
