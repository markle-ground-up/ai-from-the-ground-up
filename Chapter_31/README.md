# AI from the Ground Up — Chapter 31

Original educational project; no paid service, API key or network access required after installation.

Book target: Python 3.14.11. The included reference run and unit tests were executed using Python 3.12.16. See the dated Linux validation record below; re-run for your own platform.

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

## Held-out evaluation (added 1 January 2027)

The program prints a two-line note after the book's four lines, marking where the familiar-text example ends and the held-out evaluation begins.

The first four lines of output are the book's example: Section 31.3 prints the two NLL and perplexity lines and the 40/12 transition counts, and the third line is a sample generated sentence. In that example the three reserved test sentences also occur among the training sentences, so, as the book says, their scores show the probability calculation on familiar text, not generalization. The program now also scores three held-out sentences that do not occur in training (a unit test checks this): two recombine known words in unseen orders and one contains the unseen word "voltage", which maps to `<unk>`.

| Model | Book test perplexity (sentences also in training) | Held-out perplexity |
| --- | --- | --- |
| Unigram | 8.885285 | 10.74666 |
| Bigram | 3.099977 | 6.378386 |

The bigram model still beats the unigram baseline on unseen sentences, but its held-out perplexity is about twice the book's figure. Only the held-out numbers estimate performance on new text; with 12 held-out transitions the estimate itself is rough. The held-out sentences were also written by the author of this example knowing the models, so they are a teaching exemplar of held-out evaluation, not an independent test set.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: language_project.py matched its reference output exactly. Unit-test discovery ran 4 tests, all passed (see test_results.txt). The notebook Chapter_31_Experiment.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- Smoothing matters: the bigram's held-out perplexity is 6.22 with α = 0.1, 6.38 with α = 0.5 (the default) and 7.08 with α = 1.0. Choosing α needs held-out text other than the final test.
- Of the three held-out sentences, "pump reads temperature" uses only transitions that also occur in training; the other two contain unseen transitions. So the held-out set is new at the sentence level, and only partly at the transition level.
- Generation always samples from the raw bigram probabilities: there is no temperature or top-k control, and the <unk> token can be generated.
