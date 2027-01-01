# Chapter 5 companion: Mathematical Foundations for AI

**Target configuration:** standard CPython 3.14.11. This folder was validated on Linux; see the dated validation record below. Original results and test logs refer to the historical configuration stated below. If requirements_reference_3.12.txt is present, it preserves the original pins; requirements.txt is the target configuration. See the collection README for setup and verification.

No third-party Python packages are needed. The examples use synthetic teaching observations, not real equipment readings.

1. Open a terminal in this folder.
2. Run `python math_foundations.py` (tested with Python 3.12).
3. Compare the results to reference_run.txt.
4. Run `python -m unittest -v` to verify the seven automated tests.
5. Open zscore_simulator.html in a browser; it works without a server or internet connection. Move the sliders to explore standardized distance.

The three-row teaching dataset is represented directly in the Python file and is intentionally different from Chapter 4's larger CSV. The z-score simulator uses a separate illustrative reference mean and standard deviation.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: math_foundations.py matched its reference output exactly. Unit-test discovery ran 7 tests, all passed (see test_results.txt). The code uses only the Python standard library. See validation_python_3.14.11.txt for the dated history.

## Known limits of the printed functions (added 1 January 2027)

`dot`, `zscore` and `loss_and_gradient` are printed in the book, so they are left as printed. `loss_and_gradient([])` raises `StatisticsError` rather than `ValueError`, a NaN standard deviation passes the `zscore` guard, and an empty `dot` returns 0. The program reports population variance and covariance (dividing by n); the sample versions divide by n - 1, which is pandas' default. Adding the checks and the sample versions is a good exercise. This chapter has no requirements.txt and no notebook; it uses only the Python standard library.

## Reading the results (added 1 January 2027)

- The program reports population statistics (dividing by n). For the three temperatures 31, 39 and 51 the sample variance (dividing by n − 1, pandas' default) is 101.33 instead of 67.56, and the sample covariance with load is 250.0 instead of 166.67. The load–temperature correlation is 0.993.
- The gradient example takes one step. Repeating it converges to b = 20.33, w = 40.0 with loss 0.889; for this data, gradient descent is stable only for learning rates below about 0.79 (η = 0.1 is well inside that).
