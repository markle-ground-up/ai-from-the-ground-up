# Chapter 14: K-nearest neighbors

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Use Python 3.14.11 and a virtual environment. Install packages with `python -m pip install -r requirements.txt`. Run `python knn_project.py` from this folder. Run `python -m unittest discover -v` for checks. The notebook uses the same project module. Open it in an environment with Jupyter installed. The reference output records the fixed-seed run. Results may vary with library versions.
Open knn_simulator.html in a browser; no server required.
Dataset: synthetic original data, not actual equipment readings.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: knn_project.py matched its reference output exactly. Unit-test discovery ran 5 tests, all passed (see test_results.txt). The notebook chapter_14.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- Resistance is pure noise (the same distribution for every class); only width carries information. Standardizing gives the noise feature the same weight as width, which hurts: width alone scores higher on validation at most k (for example k = 9: 0.850 with width alone vs 0.750 with both). With class means 10, 13 and 16 mm and SD 1.4, no classifier can exceed about 0.81 expected accuracy on width.
- Running knn_project.py rewrites these tracked files with freshly computed values: synthetic_components.csv, test_predictions.csv, validation_results.csv. Treat them as outputs, not inputs.
