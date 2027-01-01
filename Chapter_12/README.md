# Chapter 12 companion

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Synthetic teaching data only. Python 3.12.16 with NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0 tested locally.

Extract and open this folder, activate your Python environment, run python -m pip install -r requirements.txt, then python evaluate_regression.py and python -m unittest -v. The notebook uses the same module. The predefined comparison selects by validation MAE and evaluates only the selected model on the reserved test set.

Compare reference_run.txt and generated CSVs. Other environments and graphical notebook interfaces not independently tested.

## Reading the selection: a tie, broken by simplicity

The quadratic model is the nominal winner, but its validation MAE (15.3831) leads the runner-up, lasso degree 5 alpha=1 (15.3888), by only 0.0057 on 48 validation rows. The program prints this margin with the paired standard error of the per-row absolute-error difference (about 0.61, roughly a hundred times the margin) and a repeated-split check: across 20 different training/validation splits of the 192 development rows (the 48 reserved test rows are never used; corrected 1 January 2027), the two models average 14.74 ± 0.87 and 15.14 ± 1.14 validation MAE, and the quadratic is lower in 16 of the 20 splits. Read the top of the table as a tie, not a ranking: with ten candidates compared on one 48-row validation set, the winning margin is split noise, and the reported validation score of the winner is itself optimistically biased by selection.

The quadratic is retained as the selected model on the secondary criterion of simplicity — degree 2 (9 polynomial terms) rather than degree 5 (55 terms) for the same validation performance — and is then refit on train+validation and evaluated once on the reserved test set, as before. When two models tie within noise, preferring the simpler, cheaper or more stable one, and saying so, is the defensible choice; crowning a winner by 0.006 MAE is not.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: evaluate_regression.py matched its reference output exactly. Unit-test discovery ran 8 tests, all passed (see test_results.txt). The notebook worked_project.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- The adjusted R² example uses the three invented (R², p) pairs of the book's worked example at n = 100; it is not computed for the candidates in the table (1 to 55 parameters, 144 training rows), and for regularized models the plain parameter count overstates the effective degrees of freedom.
- Gradient boosting's validation MAE (26.51) is well behind the polynomial models because its shallow trees (depth 2, 100 rounds, learning rate 0.05) approximate a smooth curve in steps; it is not tuned here.
- Running evaluate_regression.py rewrites these tracked files with freshly computed values: heldout_predictions.csv, synthetic_properties.csv, validation_comparison.csv. Treat them as outputs, not inputs.
- The gradient-descent example runs on a centred toy problem with a fixed learning rate of 0.1 and 200 steps, where the loss falls steadily. Too large a learning rate, unscaled features or no stopping rule can make it diverge or stall; the example does not show those cases.
