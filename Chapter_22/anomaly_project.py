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
from sklearn.metrics import confusion_matrix,precision_score,recall_score,f1_score,roc_auc_score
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
## @brief Compare z-score, isolation forest and local outlier factor detectors, each with its alert threshold at the 95th percentile of calibration scores.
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
        rows.append((name,t,tn,fp,fn,tp,precision_score(y,p,zero_division=0),recall_score(y,p),f1_score(y,p),roc_auc_score(y,s)))
        out[name+"_score"]=s;out[name+"_alert"]=p
    return pd.DataFrame(rows,columns=["model","threshold","TN","FP","FN","TP","precision","recall","F1","ROC_AUC"]),out
## @brief Run the Chapter 22 anomaly project, print the results and save the CSV files.
def main():
    r,p=compare();print(r.to_string(index=False))
    r.to_csv(HERE/"anomaly_comparison.csv",index=False);p.to_csv(HERE/"synthetic_test.csv",index=False)
    tr,cal,_,_=data();pd.DataFrame(tr,columns=["sensor_a","sensor_b"]).to_csv(HERE/"normal_training.csv",index=False)
    pd.DataFrame(cal,columns=["sensor_a","sensor_b"]).to_csv(HERE/"normal_calibration.csv",index=False)
if __name__=="__main__":main()
