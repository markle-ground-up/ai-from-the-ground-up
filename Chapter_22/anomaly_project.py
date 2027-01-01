# SPDX-License-Identifier: MIT
## @file anomaly_project.py
# @brief AI from the Ground Up - Chapter 22.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Synthetic novelty detection; calibration uses separate normal examples only."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import confusion_matrix,precision_score,recall_score,f1_score,roc_auc_score,average_precision_score
HERE=Path(__file__).resolve().parent
## @brief Generate normal training and calibration data and a labeled test set with anomalies.
#  @return Tuple (training data, calibration data, test data, test labels).
def data():
    rng=np.random.default_rng(22)
    ## @brief Generate correlated normal sensor pairs.
    #  @param n  Number of points.
    #  @return Array of shape (n, 2).
    def normal(n):
        x=rng.normal(size=n); y=.9*x+rng.normal(0,.35,n); return np.c_[x,y]
    train=normal(400);cal=normal(100)
    test_n=normal(180);test_a=normal(20);test_a[:,1]+=rng.choice([-2.5,2.5],20)
    X=np.r_[test_n,test_a];y=np.r_[np.zeros(180,dtype=int),np.ones(20,dtype=int)]
    order=rng.permutation(200)
    return train,cal,X[order],y[order]
## @brief Score points by their largest absolute z-score using training statistics.
#  @param train  Training data.
#  @param X      Points to score.
#  @return Array of scores.
def zscore(train,X):
    return np.max(np.abs((X-train.mean(axis=0))/train.std(axis=0)),axis=1)
## @brief Precision if sensitivity/specificity stayed fixed at a new prevalence.
#  precision = sens*p / (sens*p + (1-spec)*(1-p)). The test set here is 10%
#  anomalies, far above most deployments; transferring to 1% or 0.1% shows
#  the alert burden a 95th-percentile (about 5% false-alarm) threshold implies.
#  @param sensitivity  True-positive rate (recall), 0 to 1.
#  @param specificity  True-negative rate, 0 to 1.
#  @param prevalence   Fraction of anomalies, 0 to 1.
#  @return Precision at that prevalence.
#  @throws ValueError for inputs outside [0, 1] or if no alerts would occur.
def precision_at_prevalence(sensitivity,specificity,prevalence):
    for name,value in (("sensitivity",sensitivity),("specificity",specificity),
                       ("prevalence",prevalence)):
        if not 0<=value<=1: raise ValueError(name+" must be between 0 and 1")
    alerts=sensitivity*prevalence+(1-specificity)*(1-prevalence)
    if alerts==0: raise ValueError("precision is undefined when there are no alerts")
    return sensitivity*prevalence/alerts
## @brief Compare z-score, isolation forest and local outlier factor detectors, each with its alert threshold at the 95th percentile of calibration scores.
#  Average precision is reported beside ROC AUC: with rare anomalies ROC AUC
#  can look near-perfect while precision-recall ranking is much weaker.
#  @return Tuple (results DataFrame, test data with scores).
def compare():
    tr,cal,X,y=data()
    iso=IsolationForest(n_estimators=150,random_state=42).fit(tr)
    lof=make_pipeline(StandardScaler(),LocalOutlierFactor(n_neighbors=20,novelty=True)).fit(tr)
    methods={"Max absolute z":lambda a:zscore(tr,a),"Isolation forest":lambda a:-iso.score_samples(a),
             "LOF novelty":lambda a:-lof.score_samples(a)}
    rows=[];out=pd.DataFrame(dict(sensor_a=X[:,0],sensor_b=X[:,1],actual=y))
    for name,score in methods.items():
        t=np.quantile(score(cal),.95);s=score(X);p=(s>t).astype(int)
        tn,fp,fn,tp=confusion_matrix(y,p,labels=[0,1]).ravel()
        rows.append((name,t,tn,fp,fn,tp,precision_score(y,p,zero_division=0),recall_score(y,p),f1_score(y,p),roc_auc_score(y,s),average_precision_score(y,s)))
        out[name+"_score"]=s;out[name+"_alert"]=p
    return pd.DataFrame(rows,columns=["model","threshold","TN","FP","FN","TP","precision","recall","F1","ROC_AUC","average_precision"]),out
## @brief Run the Chapter 22 anomaly project, print the results and save the CSV files.
def main():
    r,p=compare();print(r.to_string(index=False))
    # Computed from the results (1 January 2027) rather than written in advance.
    pos=int(r.TP.iloc[0]+r.FN.iloc[0]);n=int(r[["TN","FP","FN","TP"]].iloc[0].sum())
    print(f"Average precision baseline at this prevalence ({pos}/{n}): {pos/n:.2f}.")
    weakest=r.loc[r.average_precision.idxmin()];ranked=r.sort_values("F1",ascending=False)
    lead,runner=ranked.iloc[0],ranked.iloc[1]
    dfp,dfn=int(runner.FP-lead.FP),int(runner.FN-lead.FN)
    edge=", ".join(f"{k} fewer {w}" for k,w in ((dfp,"FP"),(dfn,"FN")) if k>0) or "no fewer errors"
    print(f"ROC AUC ranges {r.ROC_AUC.min():.3f}-{r.ROC_AUC.max():.3f}, but average precision shows the")
    print(f"{weakest.model} ranking is the weakest; the F1 leader ({lead.model}) "
          f"has {edge} than {runner.model}.")
    print("Prevalence transfer, holding each method's sensitivity/specificity fixed:")
    worst=[]
    for row in r.itertuples():
        specificity=row.TN/(row.TN+row.FP)
        cells=[]
        for prevalence in (0.10,0.01,0.001):
            prec=precision_at_prevalence(row.recall,specificity,prevalence)
            cells.append(f"p={prevalence:.3f} precision {prec:.4f} ({1/prec:.1f} alerts/true)")
            if prevalence==0.001: worst.append(1/prec)
        print(" ",row.model,":","; ".join(cells))
    print(f"At 0.1% prevalence expect roughly {min(worst):.0f}-{max(worst):.0f} alerts per true anomaly.")
    r.to_csv(HERE/"anomaly_comparison.csv",index=False);p.to_csv(HERE/"synthetic_test.csv",index=False)
    tr,cal,_,_=data();pd.DataFrame(tr,columns=["sensor_a","sensor_b"]).to_csv(HERE/"normal_training.csv",index=False)
    pd.DataFrame(cal,columns=["sensor_a","sensor_b"]).to_csv(HERE/"normal_calibration.csv",index=False)
if __name__=="__main__":main()
