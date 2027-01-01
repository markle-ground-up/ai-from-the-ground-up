# Chapter 19: K-Means Clustering

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Use Python 3.14.11 in a virtual environment. Install with `python -m pip install -r requirements.txt`. Run `python kmeans_project.py` in this folder. Run `python -m unittest discover -v` for automated checks. The notebook uses the same project module. Open it in Jupyter or VS Code from this folder. The reference outputs reflect the pinned versions; numerical results can vary slightly by platform.
Dataset: original synthetic examples with known simulation outcomes used only for evaluation. No actual equipment measurements.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: kmeans_project.py matched its reference output exactly. Unit-test discovery ran 3 tests, all passed (see test_results.txt). The notebook chapter_19.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

Note (added 1 January 2027): running kmeans_project.py rewrites cluster_comparison.csv and synthetic_measurements.csv. On another machine the inertia values can differ in the 14th–16th significant digit (floating-point summation order), so the CSV may differ from the tracked copy although the printed results are identical.
