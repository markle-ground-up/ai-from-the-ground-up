# AI from the Ground Up — Chapter 32

Original educational project; no paid service, API key or network access required after installation.

Book target: Python 3.14.11. The included reference run and unit tests were executed using Python 3.12.16. See the dated Linux validation record below; re-run for your own platform.

Extract this ZIP to a new folder. Open that folder in VS Code or PowerShell. On Windows:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe prompt_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional: the explicit interpreter path selects the virtual environment.
For Jupyter, install ipykernel in the environment and select it as the kernel. Open the included notebook in the extracted folder. Compare the results with reference_run.txt, and inspect test_results.txt.

Chapters 32–34 use authored output fixtures, deterministic retrieval and a deterministic workflow respectively; they do not run an LLM.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.

## Scope statement (audit fix, issue #9)

No live model is called, no prompts are sent, and no prompt technique is
evaluated in this companion. `PROMPTS` in `prompt_project.py` shows the
baseline and structured prompt texts so the design choice is visible and
criticizable, but both response sets are authored fixtures: the
structured set is correct by construction and the baseline set is
written to fail. The 0/4 vs 4/4 contrast therefore demonstrates output
validation only -- it is not evidence that structured prompting improves
any model, and with four cases no rate claim would follow anyway. A real
evaluation would need a named model, stated sampling settings, and
repeated trials; none is fabricated here.

Schema (format) failure and content failure are now scored separately:
a prose answer can state the right status while failing the schema, and
well-formed JSON can state the wrong status or cite the wrong source.
Reference output regenerated with the separated columns.

    python prompt_project.py
    python -m unittest discover -v
