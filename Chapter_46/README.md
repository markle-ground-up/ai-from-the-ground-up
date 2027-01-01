# AI from the Ground Up — Chapter 46

Original educational project; no network access, paid service or API key required. All data are fictional.

Book target: Python 3.14.11. The reference run and unit tests were regenerated on 1 January 2027 using Python 3.12.3 and revalidated the same day on Python 3.14.11 (see the validation record below). This chapter is standard library only, so requirements.txt installs nothing.

Extract the ZIP into its own folder. Open PowerShell or VS Code in that folder:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe document_project.py
.\.venv\Scripts\python.exe -m unittest -v
```

Activation is optional when using the explicit interpreter path. For Jupyter, install ipykernel into your environment and select the correct kernel before opening the companion notebook. Compare the output with reference_run.txt. See also worksheet.md (separating answer quality, evidence and abstention) and Multi_Agent_Capstone.md.

## Evaluation that can fail

`document_project.py` is an honestly labelled non-LLM baseline: a deterministic keyword-tag retriever over 3 fictional documents. It copies document text verbatim; it does not generate. Its evaluation is designed so that it can fail:

- **Development questions** (5) were authored alongside the documents and contain the tag words verbatim. The baseline scores 5/5 correct source/abstention and 5/5 supported claims there — expected by construction, and not evidence that it works on new questions.
- **Held-out questions** (8) probe paraphrase ("When does the lab open?"), punctuation ("What are the hours, please?"), negation ("This is not a booking question, what are the hours?") and unanswerable topics. Expected sources/abstentions were fixed before running and the baseline was not tuned on them. They were, however, written by someone who knew how the baseline works, so they are a teaching exemplar of held-out evaluation, not an independent test set; a real evaluation would use questions gathered from users or written by someone who had not seen the system.
- **Pass criterion, stated before evaluation:** at least 6/8 held-out questions correct and every claim supported. The baseline scores 5/8 correct with 6/6 claims supported, so the verdict printed by the program is **FAIL**. That failure is the lesson: a perfect development score hid a system that misses paraphrases, punctuation variants and negations.
- **Grounding check:** `valid()` no longer requires an exact copy. It is a simplified citation/entailment-style proxy (standard library only): every number in the claim must appear in the cited source, at least half of the claim's content words must appear in the source (so a correct paraphrase passes and invented content fails), and the claim must address the question (so an exact quote from the wrong document fails). `exact_quote()` remains as a retrieval sanity check only. Word overlap is not proof of entailment — it can be fooled, for example by swapped roles or a dropped "not" — and the tests include failing cases for both the grounding check and the overall evaluation.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: document_project.py matched its reference output exactly; extension_project.py matched its reference output exactly. Unit-test discovery ran 6 tests, all passed (see test_results.txt). The notebook Chapter_46_Experiment.ipynb ran top to bottom without errors. The code uses only the Python standard library. See validation_python_3.14.11.txt for the dated history.

Earlier record, superseded by the paragraph above: The reference run and test results were regenerated after adding the held-out evaluation, using Python 3.12.3, and rerun on Python 3.14.11 with identical results; see validation_python_3.14.11.txt. Test discovery now finds 5 tests (4 in test_project.py, 1 in test_extension.py), all passing. This folder was previously run on the book target, Python 3.14.11 (29–30 December 2026), but that run predated the held-out evaluation; the revalidation on Python 3.14.11 on 1 January 2027 covers the current version.

## Investigate with code (Section 46.7)

    python extension_project.py
    python -m unittest test_extension -v

Standard library only. The book's table on this section is the output in reference_extension_run.txt (Python 3.14.11, Linux, 30 December 2026). Data are synthetic or fictional.

Notes (added 1 January 2027): `evaluate()` requires at least one answerable question, so a held-out set made only of unanswerable questions cannot pass, whatever the system does. The held-out "supported claims 6/6" includes the claim for "This is not a booking question, what are the hours?", which cites D2 because the question contains the word "booking"; the claim is supported by its source, but the source choice is wrong. Supported is not the same as correct.

## Reading the results (added 1 January 2027)

- Multi_Agent_Capstone.md asks for a held-out untrusted-content case; document_project.py and its tests do not include one, so add it when you build the capstone.
