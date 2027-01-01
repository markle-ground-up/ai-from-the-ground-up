# Chapter 20: Hierarchical Clustering and DBSCAN

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Use Python 3.14.11 in a virtual environment. Install with `python -m pip install -r requirements.txt`. Run `python density_project.py` in this folder. Run `python -m unittest discover -v` for automated checks. The notebook uses the same project module. Open it in Jupyter or VS Code from this folder. The reference outputs reflect the pinned versions; numerical results can vary slightly by platform.
Dataset: original synthetic examples with known simulation outcomes used only for evaluation. No actual equipment measurements.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: density_project.py matched its reference output exactly. Unit-test discovery ran 3 tests, all passed (see test_results.txt). The notebook chapter_20.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the comparison (added 1 January 2027)

In reference_run.txt the highest silhouette (K-means, 0.4835) belongs to a clustering that does not recover the simulated groups (ARI 0.2343), while single linkage and DBSCAN at ε = 0.15 and 0.30 recover them exactly (ARI 1.0) with a lower silhouette. This is the lesson of Section 20.6, not an error: silhouette rewards compact, well-separated groups, so on non-convex shapes such as these moons it can rank the wrong partition first. Check an internal score against known structure whenever you have it. Complete linkage (silhouette 0.4833, ARI 0.2750) shows the same trap as K-means. The silhouette column is also not comparable across every row: for DBSCAN ε = 0.10 it is computed only on the 294 non-noise points, while the other rows use all 300.

## Reading the results (added 1 January 2027)

- The ε sweep {0.10, 0.15, 0.30} shows fragmentation at 0.10 (8 clusters) but never reaches the merging failure at large ε, where the two moons become one cluster; min_samples is fixed at 5. A k-distance plot is the usual way to choose ε. The hierarchical methods are given the true number of clusters (2); in practice you would read it from a dendrogram or a distance cut.
- Running density_project.py rewrites these tracked files with freshly computed values: comparison.csv, synthetic_moons.csv. Treat them as outputs, not inputs.
- The ARI column treats DBSCAN's noise label (−1) as one more cluster. The table shows no cluster sizes: Ward splits the 300 points 199/101, although the true groups are 150/150.
