# Chapter 8 companion: Data Cleaning and Missing Values

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

Python 3.12.16, NumPy 2.3.5, pandas 2.2.3 and scikit-learn 1.8.0 were tested locally.

1. Extract the ZIP and activate your selected Python environment in the folder.
2. Install packages: python -m pip install -r requirements.txt
3. Run python clean_data.py and compare reference_run.txt.
4. Run python -m unittest -v.
5. Optionally open clean_data.ipynb in the folder and run the cells using the installed environment.

The pristine CSV is the 48-row synthetic dataset from Chapter 6. generate_dirty_data.py reproducibly creates the 50-row dirty CSV; do this in a copy of the folder for experiments. The cleaning program never uses the pristine file to fill missing values. It saves its audit and derived CSV files without modifying the original data.

The threshold for unusual temperatures is a teaching rule, not a real equipment specification. Complete-case and imputed-set MAEs are descriptive comparisons of different observations, not model validation. The separate leakage demonstration fits a mean imputer only on toy training inputs.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: clean_data.py matched its reference output exactly. Unit-test discovery ran 7 tests, all passed (see test_results.txt). The notebook clean_data.ipynb ran top to bottom without errors. Third-party packages the code imports: NumPy, pandas, scikit-learn; their tested versions are pinned in requirements.txt. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- Every injected problem is in motor A's rows, so the cleaned (complete-case) data keep only 8 of motor A's 16 readings but all 16 of B and C. Dropping rows changes which motors the results describe; report this kind of selection effect.
- Only one value is imputed, so the imputation lesson rests on a single row: imputing the median load (75.0) gives a prediction of 50.0 and moves the MAE from 1.375 to 1.646. Real missing data need a view on why values are missing (completely at random, at random, or not at random), an indicator column, and a sensitivity check.
- `main()` rewrites the output CSVs listed below, and generate_dirty_data.py rewrites dirty_motor_readings.csv. "Without modifying original data" means the pristine Chapter 6 CSV is untouched; run the generator in a copy of the folder.
- Running clean_data.py rewrites these tracked files with freshly computed values: audit.csv, complete_cases.csv, imputed_cases.csv, quarantine.csv. Treat them as outputs, not inputs.
- `inspect()` checks for exact duplicates on the raw text, before motor IDs are trimmed and upper-cased, so " a " and "A" rows are not caught as duplicates. Only a blank load counts as missing; text such as NA or -999 is marked invalid_load. Reading IDs are not validated, and only temperatures above 200 °C in magnitude are flagged for review, a teaching threshold, not a safety limit.
