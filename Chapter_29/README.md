# AI from the Ground Up — Chapter 29

Original educational project; no paid service, API key or network access required after installation.

Book target: Python 3.14.11. The included reference run and unit tests were executed using Python 3.12.16. See the dated Linux validation record below; re-run for your own platform.

Extract this ZIP to a new folder. Open that folder in VS Code or PowerShell. On Windows:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe token_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional: the explicit interpreter path selects the virtual environment.
For Jupyter, install ipykernel in the environment and select it as the kernel. Open the included notebook in the extracted folder. Compare the results with reference_run.txt, and inspect test_results.txt.

Chapters 32–34 use authored output fixtures, deterministic retrieval and a deterministic workflow respectively; they do not run an LLM.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: token_project.py matched its reference output exactly. Unit-test discovery ran 3 tests, all passed (see test_results.txt). The notebook Chapter_29_Experiment.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- The tokenizer is ASCII-only: letters outside a–z are dropped (café → caf, naïve → na, ve; Chinese text gives no tokens). It now warns when this happens. snake_case is split at the underscore.
- The "embeddings" are raw co-occurrence counts with a window of 1 from a tiny corpus, so the cosine similarities (0.800, 0.632, 0.316) reflect which words appear next to each other here. They do not separate synonyms from antonyms or related topics, change with a few sentences, and inherit any bias in the text.
