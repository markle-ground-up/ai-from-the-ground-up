# Chapter 20: Hierarchical Clustering and DBSCAN

**Target configuration:** standard CPython 3.14.11. The programs, tests and notebooks in this folder were validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Use Python 3.14.11 in a virtual environment. Install with `python -m pip install -r requirements.txt`. Run `python density_project.py` in this folder. Run `python -m unittest discover -v` for automated checks. The notebook uses the same project module. Open it in Jupyter or VS Code from this folder. The reference outputs reflect the pinned versions; numerical results can vary slightly by platform.
Dataset: original synthetic examples with known simulation outcomes used only for evaluation. No actual equipment measurements.

## Validation status (29 December 2026; rerun 30 December 2026)

This folder was run on the book target, Python 3.14.11, with the pinned packages in requirements.txt. See validation_python_3.14.11.txt for the exact results. The earlier reference files remain the record of the original Python 3.12.16 run unless the validation file says they were regenerated. The book states this result.

## Reading the comparison (added 1 January 2027)

In reference_run.txt the highest silhouette (K-means, 0.4835) belongs to a clustering that does not recover the simulated groups (ARI 0.2343), while single linkage and DBSCAN at ε = 0.15 and 0.30 recover them exactly (ARI 1.0) with a lower silhouette. This is the lesson of Section 20.6, not an error: silhouette rewards compact, well-separated groups, so on non-convex shapes such as these moons it can rank the wrong partition first. Check an internal score against known structure whenever you have it.
