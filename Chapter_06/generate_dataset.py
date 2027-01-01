# SPDX-License-Identifier: MIT
## @file generate_dataset.py
# @brief AI from the Ground Up - Chapter 6.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Generate deterministic, synthetic readings; no sensor or external source."""
from pathlib import Path
import csv

## @brief Write the synthetic motor readings (three motors, four loads, four repeats) to a CSV file.
#  @param path  Output CSV path.
def generate(path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")  # LF on every platform (1 January 2027)
        w.writerow(["reading_id", "motor_id", "load_percent", "observed_temp_c"])
        i = 0
        for motor, offset in [("A", -1), ("B", 0), ("C", 2)]:
            for repeat in range(4):
                for load in (25, 50, 75, 100):
                    i += 1
                    noise = (-1.5, -0.5, 0.5, 1.5)[repeat]
                    temp = 20 + 0.4 * load + offset + noise
                    w.writerow([i, motor, load, temp])

if __name__ == "__main__":
    generate(Path(__file__).resolve().parent / "motor_readings.csv")
