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

## @brief Calculate classification accuracy.
#  @param rows     Reading dicts.
#  @param predict  Function giving 0 or 1 for a row.
#  @return Accuracy.
def accuracy(rows,predict):
    return statistics.mean(int(predict(r)==r["review"]) for r in rows)
## @brief Choose the vibration threshold with the best training accuracy.
#  @param rows  Training rows.
#  @return Threshold.
def fit_threshold(rows):
    candidates=sorted({r["vibration"] for r in rows})
    candidates=[candidates[0]-1]+candidates+[candidates[-1]+1]
    return max(candidates,key=lambda t:accuracy(rows,lambda r:int(r["vibration"]>=t)))
## @brief Compare the threshold, hand rule and majority baseline on validation rows.
#  @param groups     Rows by split.
#  @param threshold  Vibration threshold.
#  @return Report dict.
def classification_report(groups,threshold):
    baseline=int(statistics.mean(r["review"] for r in groups["train"])>=.5)
    v=groups["validation"]
    return {"threshold":threshold,"model_accuracy":accuracy(v,lambda r:int(r["vibration"]>=threshold)),
            "hand_rule_accuracy":accuracy(v,lambda r:int(r["vibration"]>=3)),
            "baseline_accuracy":accuracy(v,lambda r:baseline)}

## @brief Calculate the absolute residual of a reading.
#  @param model  Fitted regression.
#  @param r      Reading dict.
#  @return Absolute residual.
def residual(model,r):
    return abs(r["temperature"]-predict_temp(model,r))
## @brief Set the alert cutoff at the 90th percentile of validation residuals.
#  @param model  Fitted regression.
#  @param rows   Validation rows.
#  @return Cutoff.
def calibrate(model,rows):
    scores=sorted(residual(model,r) for r in rows)
    return scores[math.ceil(.9*len(scores))-1]
## @brief Count validation alerts above the cutoff.
#  @param model   Fitted regression.
#  @param cutoff  Alert cutoff.
#  @param rows    Validation rows.
#  @return Report dict.
def anomaly_report(model,cutoff,rows):
    # The cutoff is the 90th percentile of these same validation residuals, so
    # the alert count is in-sample calibration, not a measured alert rate.
    return {"cutoff":cutoff,"validation_alerts":sum(residual(model,r)>cutoff for r in rows),
            "calibration":"in-sample: cutoff is the 90th percentile of these same validation residuals"}

## @brief Calculate the logistic sigmoid, clipping z to avoid overflow.
#  @param z  Score.
#  @return Value between 0 and 1.
def sigmoid(z):
    return 1/(1+math.exp(-max(-60,min(60,z))))
FEATURES=("vibration","temperature")
## @brief Calculate the mean and standard deviation of each input feature.
#  @param rows  Training rows.
#  @return Dict of feature to (mean, standard deviation).
def scaler(rows):
    return {k:(statistics.mean(r[k] for r in rows),statistics.pstdev(r[k] for r in rows)) for k in FEATURES}
## @brief Calculate the neuron's score from standardized inputs.
#  @param neuron  Tuple (weights, bias, scaler).
#  @param r       Reading dict.
#  @return Score.
def neuron_z(neuron,r):
    w,b,sc=neuron
    return sum(wi*(r[k]-sc[k][0])/sc[k][1] for wi,k in zip(w,FEATURES))+b
## @brief Calculate the mean log loss.
#  @param rows    Reading dicts.
#  @param neuron  Neuron parameters.
#  @return Mean log loss.
def log_loss(rows,neuron):
    eps=1e-12
    return statistics.mean(-math.log(max(eps,p)) if r["review"] else -math.log(max(eps,1-p))
                           for r in rows for p in [sigmoid(neuron_z(neuron,r))])
## @brief Train one sigmoid neuron on two standardized inputs by full-batch gradient descent.
#  @param rows    Training rows.
#  @param epochs  Number of epochs.
#  @param rate    Learning rate.
#  @return Tuple (neuron parameters, three recorded loss values).
def train_neuron(rows,epochs=3000,rate=.5):
    """Two standardized inputs, one sigmoid unit, full-batch gradient descent."""
    sc=scaler(rows); w=[0.0,0.0]; b=0.0; history=[]
    for epoch in range(epochs):
        errors=[(sigmoid(neuron_z((w,b,sc),r))-r["review"],r) for r in rows]
        w=[wi-rate*statistics.mean(e*(r[k]-sc[k][0])/sc[k][1] for e,r in errors) for wi,k in zip(w,FEATURES)]
        b-=rate*statistics.mean(e for e,r in errors)
        if epoch in (0,epochs-101,epochs-1): history.append(log_loss(rows,(w,b,sc)))
    return (w,b,sc),history
## @brief Classify a reading with the neuron.
#  @param neuron  Neuron parameters.
#  @param r       Reading dict.
#  @return 0 or 1.
def neuron_predict(neuron,r):
    return int(sigmoid(neuron_z(neuron,r))>=.5)
## @brief Report the neuron's validation accuracy and training loss.
#  @param groups   Rows by split.
#  @param neuron   Neuron parameters.
#  @param history  Loss values.
#  @return Report dict.
def neuron_report(groups,neuron,history):
    return {"validation_accuracy":accuracy(groups["validation"],lambda r:neuron_predict(neuron,r)),
            "training_loss_first_epoch":history[0],"training_loss_final":history[-1],
            "loss_change_last_100_epochs":history[1]-history[2]}

GUIDANCE={"anomaly":"A residual alert requires reviewing the input and reference model.",
          "missing":"A missing reading produces no prediction. Check the data source.",
          "review":"A review label is a demonstration, not a maintenance instruction."}
## @brief Find local guidance entries named in a question.
#  @param question  Question.
#  @return List of sources and texts.
def retrieve(question):
    words=set(question.lower().split())
    matches=[k for k in GUIDANCE if k in words]
    return [{"source":k,"text":GUIDANCE[k]} for k in matches]
## @brief Answer a request from local guidance only.
#  @param request  Request text.
#  @return Dict of status and sources.
def route(request):
    result=retrieve(request)
    return {"status":"found" if result else "no local guidance","sources":result}

## @brief Choose the review classifier using only labeled validation rows.
#  @param validation  Validation rows (never test rows).
#  @param threshold   Fitted vibration threshold.
#  @param neuron      Fitted two-feature sigmoid model.
#  @return Selected model name and both validation accuracies.
def select_review_model(validation,threshold,neuron):
    scores={"threshold":accuracy(validation,lambda r:int(r["vibration"]>=threshold)),
            "neuron":accuracy(validation,lambda r:neuron_predict(neuron,r))}
    # Prefer the simpler threshold if scores tie.
    selected="neuron" if scores["neuron"]>scores["threshold"] else "threshold"
    # Report how weak the selection evidence is: the margin in rows, the
    # discordant pairs (rows only one model gets right), and the exact
    # two-sided McNemar p-value for those discordant pairs. A 24/24 vs 22/24
    # margin is 2 discordant rows and p=0.5 -- no real evidence of a difference.
    neuron_only=sum(neuron_predict(neuron,r)==r["review"] and int(r["vibration"]>=threshold)!=r["review"] for r in validation)
    threshold_only=sum(int(r["vibration"]>=threshold)==r["review"] and neuron_predict(neuron,r)!=r["review"] for r in validation)
    n=neuron_only+threshold_only
    p_value=min(1.0,2*sum(math.comb(n,i) for i in range(min(neuron_only,threshold_only)+1))/2**n) if n else 1.0
    return {"selected":selected,"validation_accuracy":scores,
            "validation_rows":len(validation),
            "margin_rows":neuron_only-threshold_only,
            "discordant":{"neuron_only":neuron_only,"threshold_only":threshold_only},
            "mcnemar_exact_p":p_value}

## @brief Apply the frozen model choice to a valid reading.
#  @param r          Valid reading.
#  @param threshold  Fitted vibration threshold.
#  @param neuron     Fitted sigmoid model.
#  @param selected   Frozen model name.
#  @return Binary review label.
#  @throws ValueError for an unknown model name.
def review_predict(r,threshold,neuron,selected):
    if selected=="threshold":
        return int(r["vibration"]>=threshold)
    if selected=="neuron":
        return neuron_predict(neuron,r)
    raise ValueError("unknown review model")

## @brief Validate a reading and return advice using the selected model.
#  @param r          Reading dict.
#  @param model      Fitted regression.
#  @param threshold  Fitted vibration threshold.
#  @param cutoff     Calibrated residual cutoff.
#  @param neuron     Fitted sigmoid model.
#  @param selected   Frozen model name.
#  @return Status and advice, or no prediction for invalid readings.
def inspect_reading(r,model,threshold,cutoff,neuron,selected):
    if any(r.get(k) is None or isinstance(r[k],bool) or not isinstance(r[k],(int,float)) or not math.isfinite(r[k])
           for k in ("load","vibration","temperature")):
        return {"status":"missing or invalid","prediction":None}
    return {"status":"ok","predicted_temperature":predict_temp(model,r),
            "review":review_predict(r,threshold,neuron,selected),
            "review_model":selected,"residual_alert":residual(model,r)>cutoff}

## @brief Evaluate every component once on the test rows.
#  @param groups     Rows by split.
#  @param model      Fitted regression.
#  @param threshold  Vibration threshold.
#  @param cutoff     Residual cutoff.
#  @param neuron     Neuron parameters.
#  @param selected   Frozen review model name.
#  @return Report dict.
def final_report(groups,model,threshold,cutoff,neuron,selected):
    test=groups["test"]
    baseline=statistics.mean(r["temperature"] for r in groups["train"])
    return {"test_rows":len(test),"regression_mae":mae(test,lambda r:predict_temp(model,r)),
            "mean_baseline_mae":mae(test,lambda r:baseline),
            "threshold_accuracy":accuracy(test,lambda r:int(r["vibration"]>=threshold)),
            "selected_review_model":selected,
            "selected_review_accuracy":accuracy(test,lambda r:review_predict(r,threshold,neuron,selected)),
            "majority_baseline_accuracy":accuracy(test,lambda r:int(statistics.mean(q["review"] for q in groups["train"])>=.5)),
            "neuron_accuracy":accuracy(test,lambda r:neuron_predict(neuron,r)),
            "hand_rule_accuracy":accuracy(test,lambda r:int(r["vibration"]>=3)),
            "residual_alerts":sum(residual(model,r)>cutoff for r in test)}

## @brief Run this milestone and print its JSON report.
def main():
    rows=load_rows(); report={"synthetic":True,"foundation":summarize(rows)}
    groups=partition(rows); report["data"]=data_report(groups)
    model=fit_regression(groups["train"]); report["regression"]=regression_report(groups,model)
    threshold=fit_threshold(groups["train"]); report["classification"]=classification_report(groups,threshold)
    cutoff=calibrate(model,groups["validation"]); report["anomaly"]=anomaly_report(model,cutoff,groups["validation"])
    neuron,history=train_neuron(groups["train"]); report["neuron"]=neuron_report(groups,neuron,history)
    report["guidance"]=[route("review anomaly"),route("unrelated")]
    selection=select_review_model(groups["validation"],threshold,neuron)
    selected=selection["selected"]; report["review_selection"]=selection
    report["simulated_adapter"]=[inspect_reading(groups["validation"][0],model,threshold,cutoff,neuron,selected),inspect_reading({"load":None},model,threshold,cutoff,neuron,selected)]
    report["final_test"]=final_report(groups,model,threshold,cutoff,neuron,selected)
    print(json.dumps(report,indent=2,sort_keys=True,allow_nan=False))

if __name__=="__main__":
    main()
