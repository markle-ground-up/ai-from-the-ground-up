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

## Hardened guard: principals, bound approval, uniform denial (added 1 January 2027)

`guard_project.py` and `extension_project.py` are unchanged and still produce the outputs printed in Sections 43.3 and 43.7. `guard_hardened.py` and `extension_hardened.py` are further-study versions. Approval there is not a caller-supplied boolean: a trusted approval authority (a human reviewer through a separate channel in a real system, never the model or tool output) issues a token bound to one authenticated principal, action, source and answer, with an expiry and a single-use nonce. The tests deny replayed, wrong-action, wrong-principal, expired and forged tokens. Every refusal returns the same external `{"status": "denied"}`, so a caller cannot probe whether a source exists or a guessed answer was right; the detailed reason goes only to the internal audit log. Policy still lives in code and document text is data. Catalog classifications are part of the trusted base.

Malformed input (a list where text is expected, a missing or non-numeric time, a token with fields of the wrong type) also gets the uniform denial instead of a crash, and `as_untrusted_data` escapes square brackets and backslashes in document text, so the text cannot end the untrusted block early with its own closing marker (both added 1 January 2027; see the tests).

See also [Coordinated_Defensive_Review.md](Coordinated_Defensive_Review.md) for the trust-boundary review exercise (fictional records only).

    python guard_hardened.py
    python extension_hardened.py
    python -m unittest discover -v

Compare the outputs with reference_hardened_run.txt and reference_extension_hardened_run.txt.
