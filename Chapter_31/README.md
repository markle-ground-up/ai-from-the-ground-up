# AI from the Ground Up — Chapter 31

Original educational project; no paid service, API key or network access required after installation.

Book target: Python 3.14.11. The included reference run and unit tests were regenerated on 1 January 2027 using Python 3.12.3 (see the validation record below); re-run for your own platform, and revalidate on Python 3.14.11 before publication.

Extract this ZIP to a new folder. Open that folder in VS Code or PowerShell. On Windows:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe language_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional: the explicit interpreter path selects the virtual environment.
For Jupyter, install ipykernel in the environment and select it as the kernel. Open the included notebook in the extracted folder. Compare the results with reference_run.txt, and inspect test_results.txt.

Chapters 32–34 use authored output fixtures, deterministic retrieval and a deterministic workflow respectively; they do not run an LLM.

## Held-out evaluation

The 3 test sentences are genuinely held out: none of them appears among the 10 training sentences (a unit test asserts this). Two recombine known words in unseen orders ("sensor produces flow", "pump reads temperature") and one contains the unseen word "voltage", which maps to `<unk>`. The program prints both scores so the contrast is visible:

| Model | Training (in-sample) perplexity | Held-out test perplexity |
| --- | --- | --- |
| Unigram | 8.897904 | 10.74666 |
| Bigram | 3.139199 | 6.378386 |

The bigram model still beats the unigram baseline on unseen sentences, but its held-out perplexity (6.38) is about double its in-sample value (3.14). Scoring a model on sentences it was trained on flatters it; only the held-out numbers estimate performance on new text. With 3 test sentences (12 transitions) the held-out estimate itself is rough — treat it as a teaching miniature, not a precise measurement.

## Validation status (audit fix rerun, 1 January 2027)

The reference run and test results were regenerated after replacing the test set with held-out sentences, using Python 3.12.3 with the pinned NumPy in requirements.txt; see validation_python_3.14.11.txt. This folder was previously run on the book target, Python 3.14.11 (29–30 December 2026), but that run predates the held-out test set, so the chapter still needs revalidation on Python 3.14.11 before publication.
