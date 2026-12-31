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


## @brief Group readings by split, checking IDs and split names.
#  @param rows  Reading dicts.
#  @return Dict of split name to rows.
#  @throws ValueError on duplicate IDs, an unknown split, a non-finite reading or an empty split.
def partition(rows):
    if len({r["id"] for r in rows}) != len(rows):
        raise ValueError("duplicate IDs")
    for r in rows:
        if r["split"] not in ("train", "validation", "test"):
            raise ValueError("unknown split")
        if not all(math.isfinite(r[k]) for k in ("load", "vibration", "temperature")):
            raise ValueError("non-finite reading")
    groups = {s: [r for r in rows if r["split"] == s] for s in ("train", "validation", "test")}
    if not all(groups.values()):
        raise ValueError("empty split")
    return groups
## @brief Report the split counts and the training mean load.
#  @param groups  Rows by split.
#  @return Report dict.
def data_report(groups):
    return {"counts": {s:len(v) for s,v in groups.items()},
            "train_mean_load": statistics.mean(r["load"] for r in groups["train"])}

## @brief Fit temperature against load by least squares.
#  @param rows  Training rows.
#  @return Tuple (slope, intercept).
def fit_regression(rows):
    x=[r["load"] for r in rows]; y=[r["temperature"] for r in rows]
    mx,my=statistics.mean(x),statistics.mean(y)
    slope=sum((a-mx)*(b-my) for a,b in zip(x,y))/sum((a-mx)**2 for a in x)
    return slope,my-slope*mx
## @brief Predict temperature from load.
#  @param model  Tuple (slope, intercept).
#  @param r      Reading dict.
#  @return Predicted temperature.
def predict_temp(model, r):
    return model[0]*r["load"]+model[1]
## @brief Calculate the mean absolute temperature error.
#  @param rows     Reading dicts.
#  @param predict  Function giving a prediction for a row.
#  @return Mean absolute error.
def mae(rows,predict):
    return statistics.mean(abs(r["temperature"]-predict(r)) for r in rows)
## @brief Compare the regression with the mean baseline on validation rows.
#  @param groups  Rows by split.
#  @param model   Fitted regression.
#  @return Report dict.
def regression_report(groups,model):
    baseline=statistics.mean(r["temperature"] for r in groups["train"])
    v=groups["validation"]
    return {"model_mae":mae(v,lambda r:predict_temp(model,r)),
            "baseline_mae":mae(v,lambda r:baseline)}

## @brief Run this milestone and print its JSON report.
def main():
    rows=load_rows(); report={"synthetic":True,"foundation":summarize(rows)}
    groups=partition(rows); report["data"]=data_report(groups)
    model=fit_regression(groups["train"]); report["regression"]=regression_report(groups,model)
    print(json.dumps(report,indent=2,sort_keys=True,allow_nan=False))

if __name__=="__main__":
    main()
