# SPDX-License-Identifier: MIT
## @file advanced_studies.py
# @brief Offline integration investigations for the IEMS course project.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original companion project code developed with AI assistance.
# @note Preserve third-party credits; see AUTHORS.md and THIRD_PARTY_NOTICES.md.
"""Fictional fixtures only. No network, equipment control, live LLM, or new dependencies."""
import importlib.util
import json
from pathlib import Path
spec=importlib.util.spec_from_file_location("iems",Path(__file__).parent/"09_integration"/"monitor.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

## @brief Evaluate a fixed local guidance route on authored questions.
# @return Counts, exact-source agreement and individual cases.
def guidance_study():
    cases=[("review",["review"]),("anomaly",["anomaly"]),("missing",["missing"]),
           ("review anomaly",["anomaly","review"]),("unrelated",[]),("review?",["review"])]
    records=[]
    for question,expected in cases:
        result=m.route(question)
        got=sorted(x["source"] for x in result["sources"])
        records.append({"question":question,"expected":sorted(expected),"actual":got,"pass":got==sorted(expected)})
    return {"cases":records,"passed":sum(x["pass"] for x in records),"total":len(records),
            "no_source_count":sum(not x["actual"] for x in records)}

## @brief Calculate illustrative pipeline budgets, not measured latency.
# @return Two hypothetical latency cases and their slack.
def budget_study():
    deadline=100
    cases=[]
    for name,wait in [("normal",15),("long_wait",90)]:
        elapsed=sum([4,6,10,wait])
        cases.append({"case":name,"elapsed_ms":elapsed,"slack_ms":deadline-elapsed,"within_budget":elapsed<=deadline})
    return {"deadline_ms":deadline,"cases":cases}

## @brief Train and freeze models using training and validation splits.
# @return Groups, fitted regression, threshold, cutoff, neuron, and selected model name.
def prepare():
    g=m.partition(m.load_rows());model=m.fit_regression(g["train"])
    t=m.fit_threshold(g["train"]);c=m.calibrate(model,g["validation"])
    n,_=m.train_neuron(g["train"]);choice=m.select_review_model(g["validation"],t,n)["selected"]
    return g,model,t,c,n,choice

## @brief Exercise adapter acceptance and rejection with authored synthetic inputs.
# @param fitted  Tuple returned by prepare.
# @return Case count, valid count and rejection count.
def input_study(fitted):
    g,model,t,c,n,choice=fitted
    sample=dict(g["validation"][0])
    cases=[sample,dict(sample,load=0),dict(sample,temperature=None),
           dict(sample,vibration=True),dict(sample,temperature=float("inf")),{}]
    out=[m.inspect_reading(r,model,t,c,n,choice) for r in cases]
    return {"total":len(out),"valid":sum(r["status"]=="ok" for r in out),
            "rejected":sum(r["status"]!="ok" for r in out),
            "invalid_without_prediction":sum(r.get("status")!="ok" and r.get("prediction") is None for r in out)}

## @brief Demonstrate serialization and reload parity on validation readings.
# @param fitted  Tuple returned by prepare.
# @return Schema, frozen model name and exact validation advice parity.
def artifact_study(fitted):
    g,model,t,c,n,choice=fitted
    artifact={"schema":1,"regression":model,"threshold":t,"cutoff":c,"neuron":n,
              "features":list(m.FEATURES),"review_model":choice}
    # An artifact generated locally in memory, not a loader for external files.
    loaded=json.loads(json.dumps(artifact,allow_nan=False))
    assert loaded["schema"]==1 and loaded["features"]==list(m.FEATURES)
    initial=[m.inspect_reading(r,model,t,c,n,choice) for r in g["validation"]]
    replay=[m.inspect_reading(r,loaded["regression"],loaded["threshold"],
                             loaded["cutoff"],loaded["neuron"],loaded["review_model"]) for r in g["validation"]]
    return {"schema":loaded["schema"],"review_model":loaded["review_model"],
            "matched":sum(a==b for a,b in zip(initial,replay)),"total":len(replay)}

## @brief Compare a minimal input contract against a full fictional record.
# @param fitted  Tuple returned by prepare.
# @return Field counts and actual local UTF-8 JSON sizes.
def minimization_study(fitted):
    row=fitted[0]["validation"][0]
    minimal={k:row[k] for k in ("load","vibration","temperature")}
    size=lambda r:len(json.dumps(r,separators=(",",":"),allow_nan=False).encode("utf-8"))
    return {"full_fields":len(row),"minimum_fields":len(minimal),"full_bytes":size(row),"minimum_bytes":size(minimal)}

## @brief Compare paired validation decisions, without using held-out test labels.
# @param fitted  Tuple returned by prepare.
# @return Counts of paired correct and incorrect decisions.
def paired_study(fitted):
    g,_,t,_,n,_=fitted
    counts={"both_correct":0,"neuron_only":0,"threshold_only":0,"neither":0}
    for r in g["validation"]:
        a=int(r["vibration"]>=t)==r["review"];b=m.neuron_predict(n,r)==r["review"]
        key="both_correct" if a and b else "threshold_only" if a else "neuron_only" if b else "neither"
        counts[key]+=1
    return counts

## @brief Compile a small evidence matrix without silently dropping unavailable tests.
# @param guidance   Guidance-study result.
# @param inputs     Input-study result.
# @param artifact   Artifact-study result.
# @return Status of four illustrative acceptance requirements.
def evidence_study(guidance,inputs,artifact):
    return {"guidance_exact": "pass" if guidance["passed"]==guidance["total"] else "fail",
            "missing_rejection":"pass" if inputs["rejected"]==inputs["invalid_without_prediction"]==4 else "fail",
            "artifact_parity":"pass" if artifact["matched"]==artifact["total"] else "fail",
            "real_sensor_validation":"not run"}

## @brief Execute all offline studies and print their JSON outputs.
def main():
    fitted=prepare()
    guidance=guidance_study();inputs=input_study(fitted);artifact=artifact_study(fitted)
    report={"guidance":guidance,"budget":budget_study(),"inputs":inputs,"artifact":artifact,
            "minimization":minimization_study(fitted),"paired_validation":paired_study(fitted),
            "acceptance":evidence_study(guidance,inputs,artifact)}
    print(json.dumps(report,indent=2,sort_keys=True,allow_nan=False))

if __name__=="__main__":main()
