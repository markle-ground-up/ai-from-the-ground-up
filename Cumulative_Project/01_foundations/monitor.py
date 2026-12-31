# SPDX-License-Identifier: MIT
## @file monitor.py
# @brief AI from the Ground Up - Cumulative IEMS project.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Intelligent Equipment Monitoring System — fictional data; advice only."""
import argparse, csv, json, math, statistics
from pathlib import Path
DATA = Path(__file__).resolve().parents[1] / "readings.csv"
## @brief Load readings.csv and convert its fields.
#  @return List of reading dicts.
def load_rows():
    with DATA.open(newline="") as f:
        return [dict(id=int(r["id"]), split=r["split"], load=float(r["load"]),
                     vibration=float(r["vibration"]), temperature=float(r["temperature"]),
                     review=int(r["review"])) for r in csv.DictReader(f)]
## @brief Summarize the dataset and apply the hand rule to the first row.
#  @param rows  Reading dicts.
#  @return Summary dict.
def summarize(rows):
    return {"rows": len(rows), "example": rows[0],
            "rule_review": int(rows[0]["vibration"] >= 3)}


## @brief Run this milestone and print its JSON report.
def main():
    rows=load_rows(); report={"synthetic":True,"foundation":summarize(rows)}
    print(json.dumps(report,indent=2,sort_keys=True,allow_nan=False))

if __name__=="__main__":
    main()
