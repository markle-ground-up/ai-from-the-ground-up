# Chapter 12 companion

**Target configuration:** standard CPython 3.14.11. The programs, tests and notebooks in this folder were validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Synthetic teaching data only. Python 3.12.16 with NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0 tested locally.

Extract and open this folder, activate your Python environment, run python -m pip install -r requirements.txt, then python evaluate_regression.py and python -m unittest -v. The notebook uses the same module. The predefined comparison selects by validation MAE and evaluates only the selected model on the reserved test set.

Compare reference_run.txt and generated CSVs. Other environments and graphical notebook interfaces not independently tested.

## Reading the selection: a tie, broken by simplicity

The quadratic model is the nominal winner, but its validation MAE (15.3831) leads the runner-up, lasso degree 5 alpha=1 (15.3888), by only 0.0057 on 48 validation rows. The program prints this margin with the paired standard error of the per-row absolute-error difference (about 0.61, roughly a hundred times the margin) and a repeated-split check: across 20 different 60/20/20 splits the two models average 14.64 ± 1.93 and 14.71 ± 2.01 validation MAE, and the quadratic is lower in only 13 of the 20 splits. Read the top of the table as a tie, not a ranking: with ten candidates compared on one 48-row validation set, the winning margin is split noise, and the reported validation score of the winner is itself optimistically biased by selection.

The quadratic is retained as the selected model on the secondary criterion of simplicity — degree 2 (9 polynomial terms) rather than degree 5 (55 terms) for the same validation performance — and is then refit on train+validation and evaluated once on the reserved test set, as before. When two models tie within noise, preferring the simpler, cheaper or more stable one, and saying so, is the defensible choice; crowning a winner by 0.006 MAE is not.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.
