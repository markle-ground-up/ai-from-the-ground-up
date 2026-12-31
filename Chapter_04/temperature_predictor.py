# SPDX-License-Identifier: MIT
## @file temperature_predictor.py
# @brief AI from the Ground Up - Chapter 4.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 4: evaluate a fixed synthetic prediction rule using Python."""
import csv
import math
from pathlib import Path

# 1. Functions for calculation
## @brief Predict motor temperature from load with the chapter's linear rule (20 + 0.4 x load).
#  @param load  Motor load in percent.
#  @return Predicted temperature in degrees Celsius.
def predict_temperature(load):
    return 20.0 + 0.4 * load

## @brief Calculate the mean absolute error between paired lists.
#  @param actual     Observed values.
#  @param predicted  Predicted values, same length as actual.
#  @return Mean absolute error.
#  @throws ValueError if the lists are empty or of different lengths.
def mean_absolute_error(actual, predicted):
    if len(actual) != len(predicted) or len(actual) == 0:
        raise ValueError("Use non-empty lists of equal length.")
    total = 0.0
    for a, p in zip(actual, predicted):
        total += abs(a - p)
    return total / len(actual)

# 2. Read and validate data
## @brief Read load and temperature rows from a CSV file, rejecting invalid rows.
#  @param path  Path of the CSV file.
#  @return Tuple (valid, rejected): accepted (load, temperature) pairs and (line number, reason) rejections.
def read_samples(path):
    valid = []
    rejected = []
    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != ["load_percent", "observed_temp_c"]:
            raise ValueError("Unexpected CSV header.")
        for row in reader:
            line = reader.line_num
            try:
                load = float(row["load_percent"])
                actual = float(row["observed_temp_c"])
            except (ValueError, TypeError):
                rejected.append((line, "Missing or non-numeric value"))
                continue
            if not (math.isfinite(load) and math.isfinite(actual)):
                rejected.append((line, "Non-finite value"))
                continue
            if not 0.0 <= load <= 100.0:
                rejected.append((line, "Load outside 0 to 100"))
                continue
            valid.append((load, actual))
    return valid, rejected

# 3. Apply the model and report the results
## @brief Run the Chapter 4 predictor on equipment_samples.csv, print the accepted and rejected rows, write predictions.csv and print the MAE.
def main():
    samples, rejected = read_samples(Path("equipment_samples.csv"))
    print(f"Accepted rows: {len(samples)}")
    print(f"Rejected rows: {len(rejected)}")
    for line, reason in rejected:
        print(f"Line {line}: {reason}")
    if not samples:
        print("No valid observations; no error score calculated.")
        return

    actual_values = []
    predictions = []
    with open("predictions.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["load_percent", "actual_c", "predicted_c", "residual_c"])
        for load, actual in samples:
            predicted = predict_temperature(load)
            residual = actual - predicted
            actual_values.append(actual)
            predictions.append(predicted)
            writer.writerow([load, actual, predicted, residual])

    mae = mean_absolute_error(actual_values, predictions)
    print(f"Mean absolute error: {mae:.4f} C")
    print("Prediction for 75% load:", predict_temperature(75.0), "C")
    print("Saved predictions.csv")

if __name__ == "__main__":
    main()
