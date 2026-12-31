# SPDX-License-Identifier: MIT
## @file explore_data.py
# @brief AI from the Ground Up - Chapter 6.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 6: explore synthetic motor observations."""
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent

## @brief Convert the numeric columns and split valid rows from invalid ones.
#  @param raw  DataFrame read from the CSV file.
#  @return Tuple (valid rows, rejected rows) as DataFrames.
def validate(raw):
    # Preserve raw rows; convert only the named measurement columns.
    d = raw.copy()
    for col in ["load_percent", "observed_temp_c"]:
        d[col] = pd.to_numeric(d[col], errors="coerce")
    valid = (
        np.isfinite(d["load_percent"])
        & np.isfinite(d["observed_temp_c"])
        & d["load_percent"].between(0, 100)
    )
    return d.loc[valid].copy(), raw.loc[~valid].copy()

## @brief Add predicted temperature, residual and absolute error columns.
#  @param d  Validated DataFrame.
#  @return New DataFrame with the added columns.
def predict(d):
    out = d.copy()
    out["predicted_temp_c"] = 20 + 0.4 * out["load_percent"]
    out["residual_c"] = out["observed_temp_c"] - out["predicted_temp_c"]
    out["abs_error_c"] = out["residual_c"].abs()
    return out

## @brief Summarize count, mean load, mean temperature and MAE for each motor.
#  @param d  DataFrame with prediction columns.
#  @return Summary DataFrame indexed by motor_id.
def summarize(d):
    return d.groupby("motor_id", sort=True).agg(
        count=("observed_temp_c", "size"),
        mean_load=("load_percent", "mean"),
        mean_temp=("observed_temp_c", "mean"),
        mae=("abs_error_c", "mean"),
    )

## @brief Run the Chapter 6 NumPy and pandas exploration and print the results.
def main():
    print("NumPy:", np.__version__, "pandas:", pd.__version__)
    X = np.array([[1, 25], [1, 50], [1, 75]], dtype=float)
    theta = np.array([20, 0.4])
    print("X @ theta:", X @ theta)
    raw = pd.read_csv(HERE / "equipment_samples.csv")
    clean, rejected = validate(raw)
    predictions = predict(clean)
    print("Accepted:", len(clean), "Rejected:", len(rejected))
    print("MAE:", predictions["abs_error_c"].mean())
    print("RMSE:", np.sqrt(np.mean(predictions["residual_c"]**2)))
    predictions.to_csv(HERE / "predictions.csv", index=False)
    rejected.to_csv(HERE / "rejected.csv", index=False)
    larger = pd.read_csv(HERE / "motor_readings.csv")
    valid_large, rejected_large = validate(larger)
    report = summarize(predict(valid_large))
    print("Larger dataset:", larger.shape)
    print("Larger rejected:", len(rejected_large))
    print(report.to_string(float_format=lambda x: f"{x:.3f}"))
    report.to_csv(HERE / "motor_summary.csv", index_label="motor_id")

if __name__ == "__main__":
    main()
