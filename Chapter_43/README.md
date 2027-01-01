# AI from the Ground Up — Chapter 43

Original educational project; no network access, paid service or API key required. All data are fictional.

Book target: Python 3.14.11. Reference runs and unit tests were executed on Python 3.12.16. See the dated Linux validation record below.

Extract the ZIP into its own folder. Open PowerShell or VS Code in that folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe guard_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional when using the explicit interpreter path. For Jupyter, install ipykernel into your environment and select the correct kernel before opening the companion notebook. Compare the output with reference_run.txt.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.

## Investigate with code (Section 43.7)

    python extension_project.py
    python -m unittest test_extension -v

Standard library only. The book's table on this section is the output in reference_extension_run.txt (Python 3.14.11, Linux, 30 December 2026). Data are synthetic or fictional.

## Principals, bound approval, uniform denial (audit fix, issue #9)

Approval is no longer a caller-supplied boolean. A trusted approval
authority (a human reviewer via a separate channel in a real system --
never the model or tool output) mints a token bound to one authenticated
principal, action, source and answer, with an expiry and a single-use
nonce; replay, wrong-action, wrong-principal, expired and forged tokens
are denied in tests. Every refusal returns the same external
`{"status": "denied"}`, so callers cannot probe whether a source exists
or a guessed answer was right; detailed reasons go only to the internal
audit log. Policy still lives in code and document text is data.
Catalog classifications are part of the trusted base.

See also [Coordinated_Defensive_Review.md](Coordinated_Defensive_Review.md)
for the trust-boundary review exercise (fictional records only).

    python guard_project.py
    python extension_project.py
    python -m unittest discover -v
