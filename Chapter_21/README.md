# Chapter 21: Principal Component Analysis

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Use Python 3.14.11 in a virtual environment. Install with `python -m pip install -r requirements.txt`. Run `python pca_project.py` in this folder. Run `python -m unittest discover -v` for automated checks. The notebook uses the same project module. Open it in Jupyter or VS Code from this folder. The reference outputs reflect the pinned versions; numerical results can vary slightly by platform.
Dataset: scikit-learn bundled load_digits(), fixed benchmark. The NPZ includes original and reconstructed 64-pixel vectors for the test partition.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: pca_project.py matched its reference output apart from environment lines or floating-point rounding. Unit-test discovery ran 4 tests, all passed (see test_results.txt). The notebook chapter_21.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

Note (added 1 January 2027): running pca_project.py rewrites pca_comparison.csv, variance.csv and reconstructions.npz. The k=64 reconstruction error is at the level of floating-point rounding (about 4e-29) and changes between runs and machines, so these files may differ from the tracked copies although the printed results are the same.

## Reading the results (added 1 January 2027)

- The number of components is compared using test-set reconstruction error, which should not be used to choose k. A label-free rule on the training data: 80% of variance needs 13 components, 90% needs 21, 95% needs 28 and 99% needs 41.
- The cumulative variance reaches 1.0 by about 61 components; the last three components are at rounding level (variance ratios about 7e-34, eigenvalues about 1e-30), because some pixels are constant. This is covariance PCA on unscaled pixels; standardizing would divide near-constant pixels by near-zero standard deviations.
- Running pca_project.py rewrites these tracked files with freshly computed values: pca_comparison.csv, reconstructions.npz, variance.csv. Treat them as outputs, not inputs.
