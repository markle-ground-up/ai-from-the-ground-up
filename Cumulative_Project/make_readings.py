# SPDX-License-Identifier: MIT
## @file make_readings.py
# @brief AI from the Ground Up - Cumulative IEMS project.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Regenerate the review labels in readings.csv (documents how the synthetic labels were made).
Review is 1 when vibration + 0.06 x (temperature - 45) + noise >= 3.0, noise ~ N(0, 0.35), seed 21.
So the labels are related to the hand rule (vibration >= 3) but do not follow it exactly."""
import csv, math, random
from pathlib import Path
DATA = Path(__file__).resolve().parent / "readings.csv"
rows = list(csv.DictReader(DATA.open(newline="")))
rng = random.Random(21)
for r in rows:
    u, v = rng.random(), rng.random()
    noise = 0.35 * math.sqrt(-2 * math.log(1 - u)) * math.cos(2 * math.pi * v)
    r["review"] = str(int(float(r["vibration"]) + 0.06 * (float(r["temperature"]) - 45) + noise >= 3.0))
with DATA.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")  # LF on every platform (1 January 2027)
    w.writeheader(); w.writerows(rows)
print("labels written:", sum(int(r["review"]) for r in rows), "of", len(rows), "are review = 1")
