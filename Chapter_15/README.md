# Chapter 15: Decision trees and random forests

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Use Python 3.14.11 and a virtual environment. Install packages with `python -m pip install -r requirements.txt`. Run `python tree_project.py` from this folder. Run `python -m unittest discover -v` for checks. The notebook uses the same project module. Open it in an environment with Jupyter installed. The reference output records the fixed-seed run. Results may vary with library versions.
Dataset: scikit-learn bundled load_digits(); no download required. See scikit-learn dataset documentation.

## Reading the selection: a one-image margin

The 50-tree forest is the nominal winner with 352/360 validation images correct, ahead of the 100-tree forest at 351/360 — a margin of one image. The program prints the counts, the margin, and a seed check (validation correct-counts for 50- and 100-tree forests under seeds 0–2), because that check is the honest reading: reseeding moves each forest by several images and can reverse the order, so forest size beyond about 50 trees has plateaued here and the 50-vs-100 difference is seed/split noise. The real effect in the table is 10 trees (334/360) to 50 trees (352/360). The 50-tree forest is retained, and on an exact tie the cheaper (smaller) forest is preferred explicitly rather than whichever row is listed first. Likewise the test result, 349/360, carries an approximate 95% Wilson interval of 0.946–0.983; do not over-read the third decimal.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: tree_project.py matched its reference output exactly. Unit-test discovery ran 5 tests, all passed (see test_results.txt). The notebook chapter_15.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- Running tree_project.py rewrites these tracked files with freshly computed values: test_predictions.csv, validation_results.csv. Treat them as outputs, not inputs.
- The comparison uses accuracy only. Three of the test errors are an 8 predicted as a 1; per-class recall or macro F1 would show which digits are hard. Chapters 15 and 16 use the same digit split and test set, so comparing their test scores is fair, but do not use that test set to choose between the chapters' models.
