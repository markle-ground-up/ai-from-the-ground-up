# Chapter 18: Pipelines, Cross-Validation and Hyperparameter Optimization

**Target configuration:** standard CPython 3.14.11. The programs, tests and notebooks in this folder were validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Use Python 3.14.11 in a virtual environment. Install with `python -m pip install -r requirements.txt`. Run `python pipelines_project.py` in this directory. Run `python -m unittest discover -v` for automated checks. Open the notebook in Jupyter or VS Code in the same folder. Record your software versions. Reference outputs use the pinned versions listed in requirements.txt.
Data: original synthetic teaching examples; not actual inspection measurements.

## Reading the selection: the "best" hyperparameters are tied

Grid search always returns a best row, but here the nominal winner (RBF, C=1, gamma=0.1, CV macro F1 0.955884) leads the runner-up (RBF, C=1, gamma='scale', 0.955629) by only 0.000255, against fold-to-fold standard deviations of about 0.025 and 0.033 — the margin is roughly a hundredth of the fold variation. The program prints the margin, the fold SDs, and the one-standard-error band: several configurations, including simpler linear-kernel models (best linear CV macro F1 about 0.951), lie within one standard error of the best and are effectively tied with it. A one-standard-error rule would prefer one of those simpler configurations; repeated or nested cross-validation would be needed to estimate the tuning procedure's performance rather than the winner's score. The nominal winner is kept for the single test evaluation (112/120 correct; approximate 95% Wilson interval 0.874–0.966, so the test set is too small to rank these configurations either), but it should be read as "one of several tied configurations", not as a discovered optimum.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.
