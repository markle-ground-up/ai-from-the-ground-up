# AI from the Ground Up — Chapter 41

Original educational project; no network access, paid service or API key required. All data are fictional.

Book target: Python 3.14.11. Reference runs and unit tests were executed on Python 3.12.16. See the dated Linux validation record below; confirm your intended platform before publication.

Extract the ZIP into its own folder. Open PowerShell or VS Code in that folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe detection_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional when using the explicit interpreter path. For Jupyter, install ipykernel into your environment and select the correct kernel before opening the companion notebook. Compare the output with reference_run.txt.

## Further checks (added 1 January 2027)

The first six lines of output are the book's worked example 41.1 and are unchanged. The program then prints further checks from a companion audit:

- **Baselines on the same cost.** Alerting on every row costs 4 on validation and 6 on test; never alerting costs 12 on both. The book's threshold 3.5 costs 6 on validation and 6 on test, so on this tiny example it does not beat alert-everything. A threshold should always be compared with these trivial policies.
- **A wider search.** The book searches three candidates around the training midpoint. Trying every distinct validation score finds threshold 3 with validation cost 3, but it costs 7 on the test set, no better than 3.5. With 8 validation rows, a closer fit to the validation set is not evidence of a better rule.
- **Prevalence transfer.** Holding the test sensitivity (0.75) and specificity (0.50) fixed, precision falls from 50% at the test prevalence of 40% to about 1.5% at 1% prevalence. This links the main experiment to the rare-event extension below.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.

## Investigate with code (Section 41.5)

    python extension_project.py
    python -m unittest test_extension -v

Standard library only. The book's table on this section is the output in reference_extension_run.txt (Python 3.14.11, Linux, 30 December 2026). Data are synthetic or fictional.
