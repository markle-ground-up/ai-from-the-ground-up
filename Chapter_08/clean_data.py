# SPDX-License-Identifier: MIT
## @file clean_data.py
# @brief AI from the Ground Up - Chapter 8.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Auditable cleaning of synthetic data; no original CSV is overwritten."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
HERE=Path(__file__).resolve().parent
FIELDS=["reading_id","motor_id","load_percent","observed_temp_c"]

## @brief Load the dirty readings as text so no value is converted silently.
#  @return DataFrame of strings.
def load_raw():
    return pd.read_csv(HERE/"dirty_motor_readings.csv",dtype=str,keep_default_na=False)

## @brief Validate every row, record the first problem found, and separate complete rows from rows with missing values.
#  @param raw  DataFrame from load_raw().
#  @return Tuple (complete rows, rows with missing values, audit table with a status for every source row).
def inspect(raw):
    d=raw.copy()
    audit=raw.copy()
    audit.insert(0,"source_row",np.arange(1,len(raw)+1))
    status=pd.Series("eligible",index=d.index)
    ## @brief Record a reason for rows that are still eligible and match a mask.
    #  @param mask    Boolean Series selecting rows.
    #  @param reason  Reason to record.
    def mark(mask,reason):
        status.loc[(status=="eligible") & mask]=reason
    # Only one exact copy is retained; conflicting IDs are quarantined.
    duplicate=raw.duplicated(subset=FIELDS,keep="first")
    mark(duplicate,"exact_duplicate")
    remaining=raw.loc[~duplicate]
    conflicting=remaining["reading_id"].duplicated(keep=False)
    mark(d.index.isin(remaining.index[conflicting]),"conflicting_id")
    d["motor_id"]=d["motor_id"].str.strip().str.upper()
    blank_load=d["load_percent"].str.strip().eq("")
    d["load_percent"]=pd.to_numeric(d["load_percent"],errors="coerce")
    d["observed_temp_c"]=pd.to_numeric(d["observed_temp_c"],errors="coerce")
    mark(~d["motor_id"].isin(["A","B","C"]),"invalid_motor")
    mark(~blank_load & (~np.isfinite(d["load_percent"]) |
         ~d["load_percent"].between(0,100)),"invalid_load")
    mark(~np.isfinite(d["observed_temp_c"]),"invalid_target")
    # A teaching review threshold, NOT a real hardware safety specification.
    mark(d["observed_temp_c"].abs()>200,"review_temperature")
    mark(blank_load,"missing_load")
    audit["normalized_motor_id"]=d["motor_id"]
    audit["status"]=status
    d.insert(0,"source_row",audit["source_row"])
    complete=d.loc[status=="eligible"].copy()
    missing=d.loc[status=="missing_load"].copy()
    return complete,missing,audit

## @brief Calculate the MAE of the fixed rule 20 + 0.4 x load.
#  @param d  Cleaned DataFrame.
#  @return Mean absolute error in degrees Celsius.
def fixed_mae(d):
    error=d["observed_temp_c"]-(20+.4*d["load_percent"])
    return error.abs().mean()

## @brief Show that an imputer must be fitted on training data only.
#  @return Tuple (imputed train values, imputed test values, correct fill value, leaked fill value).
def leakage_demo():
    # Separate illustration: train mean 40, combined mean 55.
    train=pd.DataFrame({"load_percent":[20.,40.,60.,np.nan]})
    test=pd.DataFrame({"load_percent":[100.,np.nan]})
    imputer=SimpleImputer(strategy="mean")
    train_clean=imputer.fit_transform(train)
    test_clean=imputer.transform(test)
    combined=pd.concat([train,test],ignore_index=True)
    wrong=SimpleImputer(strategy="mean").fit(combined)
    return train_clean.ravel(),test_clean.ravel(),imputer.statistics_[0],wrong.statistics_[0]

## @brief Run the Chapter 8 cleaning project and print the audit results.
def main():
    raw=load_raw()
    complete,missing,audit=inspect(raw)
    print("Raw rows:",len(raw))
    print(audit["status"].value_counts().to_string())
    print("Complete-case MAE:",round(fixed_mae(complete),6))
    # Descriptive demonstration only, not fit for held-out evaluation.
    estimated=missing.copy()
    estimated["load_percent"]=complete["load_percent"].median()
    estimated["load_imputed"]=True
    combined=pd.concat([complete.assign(load_imputed=False),estimated],
                       ignore_index=True)
    print("Complete median load:",complete["load_percent"].median())
    print("Imputed rows:",len(estimated))
    print("Imputed-set MAE:",round(fixed_mae(combined),6))
    print("Imputed row prediction:",(20+.4*estimated["load_percent"]).tolist())
    tr,te,correct,wrong=leakage_demo()
    print("Train-only mean:",correct,"Leaky combined mean:",wrong)
    print("Train transformed:",tr,"Test transformed:",te)
    audit.to_csv(HERE/"audit.csv",index=False)
    complete.to_csv(HERE/"complete_cases.csv",index=False)
    combined.to_csv(HERE/"imputed_cases.csv",index=False)
    audit.loc[~audit["status"].isin(["eligible","missing_load"])].to_csv(
        HERE/"quarantine.csv",index=False)

if __name__=="__main__":
    main()
