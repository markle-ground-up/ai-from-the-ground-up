# Chapter 11 companion

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Synthetic teaching data only. Python 3.12.16 with NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0 tested locally.

Extract and open this folder, activate your Python environment, run python -m pip install -r requirements.txt, then python property_models.py and python -m unittest -v. The notebook uses the same module. Validation only; hold the test rows for Chapter 12.

Compare reference_run.txt and generated CSVs. Other environments and graphical notebook interfaces not independently tested.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: property_models.py matched its reference output exactly. Unit-test discovery ran 4 tests, all passed (see test_results.txt). The notebook worked_project.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- The data are generated from a quadratic in area (0.012 × (area − 100)²) plus noise with SD 18, so the quadratic model is the true family. Noise with SD 18 alone gives an MAE of about 18 × √(2/π) ≈ 14.4, so the quadratic's validation MAE 15.38 is near the floor and no model can do much better.
- The ranking comes from one 48-row validation split. The degree-5 model has 55 polynomial terms fitted on 144 rows. Chapter 12 shows that the top two candidates can be effectively tied; read this table the same way.
- Running property_models.py rewrites these tracked files with freshly computed values: partitions.csv, synthetic_properties.csv, validation_results.csv. Treat them as outputs, not inputs.
- All the nonlinear models here are polynomials; transformations, splines, kernels and trees are other options. Areas outside 45–220 m² are extrapolation, where polynomials can swing widely. The linear model's coefficients are biased because the true curve is quadratic in area.
