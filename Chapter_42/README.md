# AI from the Ground Up — Chapter 42

Original educational project; no network access, paid service or API key required. All data are fictional.

Book target: Python 3.14.11. Reference runs and unit tests were executed on Python 3.12.16. See the dated Linux validation record below.

Extract the ZIP into its own folder. Open PowerShell or VS Code in that folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe robustness_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional when using the explicit interpreter path. For Jupyter, install ipykernel into your environment and select the correct kernel before opening the companion notebook. Compare the output with reference_run.txt.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: robustness_project.py matched its reference output exactly; extension_project.py matched its reference output exactly; adversarial_project.py matched its reference output exactly. Unit-test discovery ran 12 tests, all passed (see test_results.txt). The notebook Chapter_42_Experiment.ipynb ran top to bottom without errors. The code uses only the Python standard library. See validation_python_3.14.11.txt for the dated history.

## Investigate with code (Section 42.5)

    python extension_project.py
    python -m unittest test_extension -v

Standard library only. The book's table in this section is the offsets -3 to +3 of reference_extension_run.txt; those rows are unchanged. The offsets beyond ±3 and the closing note were added on 1 January 2027 (see below). Data are synthetic or fictional.

## Adversarial ML and model protection (audit fix, issue #9)

`adversarial_project.py` adds, on a fictional toy classifier you own:
bounded-perturbation evasion (flip success measured against an
L-infinity budget -- robustness is a budget statement, not yes/no) and
model protection (SHA-256 artifact checksum verification, role-based
access control, and a per-principal query rate limit that bounds
probing). Defensive framing only; no real model, data, or network.

    python adversarial_project.py
    python -m unittest discover -v

The extension sweep now runs from -6 to +6 so the review band's failure
under larger shift is visible: coverage rises again while decided
accuracy falls, because wrong readings leave the band (confident
errors). Reference extension output regenerated.

## Reading the results (added 1 January 2027)

- ModelGate trusts the principal and role strings it is given, so a caller who changes names gets new query budgets, and the limit never resets. The checksum is computed on the same artifact that main() then checks, so it shows the mechanism, not provenance from a trusted source; a denied query returns None with no log entry.
- There is no poisoning, backdoor, model-extraction or membership-inference exercise; those attacks are described in the book only.
