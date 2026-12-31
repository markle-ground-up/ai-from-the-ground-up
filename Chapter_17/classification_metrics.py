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
        recall=recall_score(y,p,zero_division=0),specificity=tn/(tn+fp),
        f1=f1_score(y,p,zero_division=0),balanced_accuracy=balanced_accuracy_score(y,p),
        mcc=matthews_corrcoef(y,p))

## @brief Compare three thresholds and print the metrics and ROC AUC.
def main():
    d=dataset();d.to_csv(HERE/"inspection_scores.csv",index=False)
    results=pd.DataFrame([measure(d.actual,d.score,t) for t in [.3,.5,.7]])
    print(results.to_string(index=False)); print("ROC AUC:",roc_auc_score(d.actual,d.score))
    print("Average precision:",average_precision_score(d.actual,d.score))
    print(classification_report(d.actual,(d.score>=.5).astype(int),zero_division=0))
    results.to_csv(HERE/"threshold_metrics.csv",index=False)
    fpr,tpr,t=roc_curve(d.actual,d.score);pd.DataFrame(dict(fpr=fpr,tpr=tpr,threshold=t)).to_csv(HERE/"roc_points.csv",index=False)
    precision,recall,t=precision_recall_curve(d.actual,d.score);pd.DataFrame(dict(precision=precision,recall=recall)).to_csv(HERE/"pr_points.csv",index=False)

if __name__=="__main__":main()
