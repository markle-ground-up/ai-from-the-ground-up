# SPDX-License-Identifier: MIT
## @file deployment_project.py
# @brief AI from the Ground Up - Chapter 38.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Local JSON model artifact and strict input checks; no arbitrary object loading."""
import json,math
from pathlib import Path
MODEL={"version":1,"features":["temperature_c","vibration_index"],"weights":[0.2,0.5],"bias":-6.0}
## @brief Check that a value is a finite int or float within 10,000.
#  @param x  Value.
#  @return True if acceptable.
def finite(x):
    return type(x) in (int,float) and math.isfinite(x) and abs(x)<=10000
## @brief Load the model file and check its contract.
#  @param p  Path of model.json.
#  @return Model dict.
#  @throws ValueError if the schema or contract does not match.
def load_model(p):
    m=json.loads(Path(p).read_text())
    if not isinstance(m,dict) or set(m)!={"version","features","weights","bias"}:raise ValueError("model schema")
    if type(m["version"]) is not int or m["version"]!=1 or m["features"]!=MODEL["features"]:raise ValueError("model contract")
    if not isinstance(m["weights"],list) or len(m["weights"])!=2 or not all(finite(v) for v in m["weights"]) or not finite(m["bias"]):raise ValueError("invalid numeric parameter")
    return m
## @brief Check an input row and return a versioned prediction.
#  @param m    Model dict.
#  @param row  Input dict.
#  @return Dict of version, label and score.
#  @throws ValueError if the input is invalid or out of range.
def predict(m,row):
    if not isinstance(row,dict) or set(row)!=set(m["features"]):raise ValueError("input schema")
    t,v=(row[k] for k in m["features"])
    if not all(finite(x) for x in (t,v)) or not(-20<=t<=80 and 0<=v<=10):raise ValueError("input outside demonstration bounds")
    score=sum(row[k]*w for k,w in zip(m["features"],m["weights"]))+m["bias"]
    return {"version":m["version"],"label":int(score>=0),"score":round(score,6)}
## @brief Load the model and print predictions for valid and invalid rows.
def main():
    m=load_model(Path(__file__).with_name("model.json"))
    for row in ({"temperature_c":20,"vibration_index":2},{"temperature_c":30,"vibration_index":4},{"temperature_c":100,"vibration_index":2}):
        try:print(row,predict(m,row))
        except ValueError as exc:print(row,"rejected:",exc)
if __name__=="__main__":main()
