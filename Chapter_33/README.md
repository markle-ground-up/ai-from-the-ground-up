# AI from the Ground Up — Chapter 33

Original educational project; no paid service, API key or network access required after installation.

Book target: Python 3.14.11. The included reference run and unit tests were executed using Python 3.12.16. See the dated Linux validation record below; re-run for your own platform.

Extract this ZIP to a new folder. Open that folder in VS Code or PowerShell. On Windows:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe retrieval_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional: the explicit interpreter path selects the virtual environment.
For Jupyter, install ipykernel in the environment and select it as the kernel. Open the included notebook in the extracted folder. Compare the results with reference_run.txt, and inspect test_results.txt.

Chapters 32–34 use authored output fixtures, deterministic retrieval and a deterministic workflow respectively; they do not run an LLM.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: retrieval_project.py matched its reference output exactly. Unit-test discovery ran 3 tests, all passed (see test_results.txt). The notebook Chapter_33_Experiment.ipynb ran top to bottom without errors. The code uses only the Python standard library. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- Scope: this companion covers retrieval and abstention only. It does not generate answers, split documents into chunks, or use learned embeddings; answer() returns the top document verbatim, and "citation correctness" means the right document ID.
- The abstention threshold 0.25 was chosen and reported on the same six questions (5 of 6 correct), so that score is in-sample; a new set of questions is needed to estimate it. Document D5 is never the expected answer.
- Retrieval is plain word counting: negation is ignored, only ASCII words count, numbers are matched as text, and repeating a word in the query increases its weight.
