# SPDX-License-Identifier: MIT
## @file classification_metrics.py
# @brief AI from the Ground Up - Chapter 17.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Evaluate fixed, illustrative inspection predictions, including threshold curves."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.metrics import (confusion_matrix,classification_report,accuracy_score,
    precision_score,recall_score,f1_score,balanced_accuracy_score,roc_auc_score,
    roc_curve,precision_recall_curve,average_precision_score,matthews_corrcoef)
HERE=Path(__file__).resolve().parent

## @brief Create 100 labeled inspection scores (20 positive).
#  @return DataFrame of actual classes and scores.
def dataset():
    # 20 positive and 80 negative synthetic observations; tied thresholds avoided.
    rng=np.random.default_rng(17)
    y=np.r_[np.ones(20,dtype=int),np.zeros(80,dtype=int)]
    scores=np.r_[rng.uniform(.51,.95,14),rng.uniform(.10,.49,6),
                 rng.uniform(.51,.85,6),rng.uniform(.01,.49,74)]
    order=rng.permutation(len(y))
    return pd.DataFrame({"actual":y[order],"score":scores[order]})

## @brief Calculate the confusion matrix and metrics at one threshold.
#  @param y       Actual classes (0 or 1).
#  @param scores  Predicted scores.
#  @param t       Decision threshold.
#  @return Dict of threshold, TN, FP, FN, TP and the derived metrics.
def measure(y,scores,t=.5):
    p=(np.asarray(scores)>=t).astype(int)
    tn,fp,fn,tp=confusion_matrix(y,p,labels=[0,1]).ravel()
    return dict(threshold=t,TN=tn,FP=fp,FN=fn,TP=tp,
        accuracy=accuracy_score(y,p),precision=precision_score(y,p,zero_division=0),
        recall=recall_score(y,p,zero_division=0),specificity=tn/(tn+fp) if tn+fp else 0.0,
        f1=f1_score(y,p,zero_division=0),balanced_accuracy=balanced_accuracy_score(y,p),
        mcc=matthews_corrcoef(y,p))

## @brief Precision if sensitivity/specificity stayed fixed at a new prevalence.
#  precision = sens*p / (sens*p + (1-spec)*(1-p)). Precision is not a property
#  of the detector alone: at lower prevalence the same false-positive rate is
#  spread over far more negatives, so most alerts become false.
#  @param sensitivity  True-positive rate (recall), 0 to 1.
#  @param specificity  True-negative rate, 0 to 1.
#  @param prevalence   Fraction of positives, 0 to 1.
#  @return Precision at that prevalence.
#  @throws ValueError for inputs outside [0, 1] or if no alerts would occur.
def precision_at_prevalence(sensitivity,specificity,prevalence):
    for name,value in (("sensitivity",sensitivity),("specificity",specificity),
                       ("prevalence",prevalence)):
        if not 0<=value<=1: raise ValueError(name+" must be between 0 and 1")
    alerts=sensitivity*prevalence+(1-specificity)*(1-prevalence)
    if alerts==0: raise ValueError("precision is undefined when there are no alerts")
    return sensitivity*prevalence/alerts
## @brief Accuracy of the trivial all-negative policy (never alert).
#  Any accuracy claim should be read against this baseline.
#  @param y  Actual classes (0 or 1).
#  @return Fraction of negatives, i.e. 1 - prevalence.
def all_negative_accuracy(y):
    y=np.asarray(y)
    if y.size==0 or not np.isin(y,(0,1)).all():  # input check added 1 January 2027
        raise ValueError("labels must be a non-empty array of 0s and 1s")
    return float(np.mean(y==0))
## @brief Compare three thresholds and print the metrics and ROC AUC.
def main():
    d=dataset();d.to_csv(HERE/"inspection_scores.csv",index=False)
    results=pd.DataFrame([measure(d.actual,d.score,t) for t in [.3,.5,.7]])
    print(results.to_string(index=False)); print("ROC AUC:",roc_auc_score(d.actual,d.score))
    print("Average precision:",average_precision_score(d.actual,d.score),
          f"(baseline at this prevalence: {d.actual.mean():.2f})")
    r=measure(d.actual,d.score,.5)
    print("All-negative baseline accuracy:",all_negative_accuracy(d.actual),
          f"(never alerting already scores this; compare {r['accuracy']:.2f} at threshold 0.5)")
    print("Prevalence transfer at threshold 0.5, holding sensitivity",
          round(r["recall"],3),"and specificity",round(r["specificity"],3),"fixed:")
    for prevalence in (0.20,0.05,0.01,0.001):
        prec=precision_at_prevalence(r["recall"],r["specificity"],prevalence)
        print(f"  prevalence {prevalence:.3f} precision {prec:.4f}")
    print(f"Precision {r['precision']:.2f} here is at {d.actual.mean():.0%} prevalence; at 1% it would be about "
          f"{precision_at_prevalence(r['recall'],r['specificity'],0.01):.3f}.")
    print(classification_report(d.actual,(d.score>=.5).astype(int),zero_division=0))
    results.to_csv(HERE/"threshold_metrics.csv",index=False)
    fpr,tpr,t=roc_curve(d.actual,d.score);pd.DataFrame(dict(fpr=fpr,tpr=tpr,threshold=t)).to_csv(HERE/"roc_points.csv",index=False)
    precision,recall,t=precision_recall_curve(d.actual,d.score);pd.DataFrame(dict(precision=precision,recall=recall)).to_csv(HERE/"pr_points.csv",index=False)

if __name__=="__main__":main()
