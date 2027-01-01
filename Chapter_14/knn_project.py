# SPDX-License-Identifier: MIT
## @file knn_project.py
# @brief AI from the Ground Up - Chapter 14.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Synthetic component grouping with two differently scaled measurements."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score,confusion_matrix
HERE=Path(__file__).resolve().parent
FEATURES=["width_mm","resistance_ohm"]
## @brief Generate 300 synthetic components in three classes.
#  @return DataFrame of component features and classes.
def generate():
    rng=np.random.default_rng(19); rows=[]
    for label,mean in [("A",10.),("B",13.),("C",16.)]:
        for width,resistance in zip(rng.normal(mean,1.4,100),rng.normal(1000,160,100)):
            rows.append((len(rows)+1,width,resistance,label))
    return pd.DataFrame(rows,columns=["component_id",*FEATURES,"component_class"])
## @brief Split the data 60/20/20 with stratification.
#  @param d  Component DataFrame.
#  @return Tuple (train, validation, test).
def split(d):
    dev,test=train_test_split(d,test_size=.2,random_state=42,stratify=d.component_class)
    tr,val=train_test_split(dev,test_size=.25,random_state=42,stratify=dev.component_class)
    return tr,val,test
## @brief Compare k-NN with and without scaling for several k, then test the best on the test set.
#  @param d  Component DataFrame.
#  @return Tuple (results DataFrame, best setting, test accuracy, test predictions).
def compare(d):
    tr,val,test=split(d);rows=[];models={}
    for scaled in (False,True):
        for k in (1,3,5,9,15):
            m=KNeighborsClassifier(n_neighbors=k)
            if scaled:m=make_pipeline(StandardScaler(),m)
            m.fit(tr[FEATURES],tr.component_class)
            key=(scaled,k);models[key]=m
            rows.append({"scaled":scaled,"k":k,"train_accuracy":m.score(tr[FEATURES],tr.component_class),"val_accuracy":m.score(val[FEATURES],val.component_class)})
    results=pd.DataFrame(rows).sort_values(["val_accuracy","k","scaled"],ascending=[False,True,False])
    best=results.iloc[0];key=(bool(best.scaled),int(best.k))
    dev=pd.concat([tr,val]);m=models[key].fit(dev[FEATURES],dev.component_class)
    pred=m.predict(test[FEATURES]);return results,key,accuracy_score(test.component_class,pred),test.assign(predicted_class=pred)
## @brief Run the Chapter 14 k-NN project and print the results.
def main():
    d=generate();d.to_csv(HERE/"synthetic_components.csv",index=False)
    results,key,acc,p=compare(d)
    print(results.to_string(index=False,float_format=lambda x:f"{x:.4f}"))
    print("Selected scaled,k:",key,"test accuracy:",acc)
    print("Confusion matrix:",confusion_matrix(p.component_class,p.predicted_class,labels=["A","B","C"]).tolist())
    margin_note(d,results,key)
## @brief Print how wide the validation margin is and how much the final refit moved the test score
#  (added 1 January 2027).
#  @param d        Full dataset.
#  @param results  Sorted validation table.
#  @param key      Selected (scaled, k).
def margin_note(d,results,key):
    tr,val,test=split(d);n=len(val)
    first,second=results.iloc[0],results.iloc[1]
    a,b=int(round(first.val_accuracy*n)),int(round(second.val_accuracy*n))
    lo,hi=wilson(a,n)
    print(f"Margin: scaled={bool(first.scaled)} k={int(first.k)} leads scaled={bool(second.scaled)} k={int(second.k)} "
          f"by {a-b} of {n} validation rows ({a} vs {b}); one row is {100/n:.1f} percentage points and the "
          f"95% Wilson interval for {a}/{n} is {lo:.3f}-{hi:.3f}, so the choice of k is not settled by this split. "
          f"Exact ties go to the smaller k.")
    m=KNeighborsClassifier(n_neighbors=key[1])
    if key[0]:m=make_pipeline(StandardScaler(),m)
    m.fit(tr[FEATURES],tr.component_class)
    print(f"Test accuracy fitted on training rows only: {m.score(test[FEATURES],test.component_class):.4f}; "
          f"after refitting on training + validation rows: see above. Part of the difference is which rows were used, not k.")
## @brief 95% Wilson score interval for a proportion (added 1 January 2027).
#  @param k  Successes.
#  @param n  Trials (must be positive).
#  @return Tuple (low, high).
#  @throws ValueError if n is not positive or k is outside 0..n.
def wilson(k,n,z=1.959963984540054):
    if n<=0 or not 0<=k<=n: raise ValueError("need 0 <= k <= n and n > 0")
    phat=k/n;den=1+z*z/n;centre=(phat+z*z/(2*n))/den
    half=z*((phat*(1-phat)/n+z*z/(4*n*n))**.5)/den
    return centre-half,centre+half
    results.to_csv(HERE/"validation_results.csv",index=False);p.to_csv(HERE/"test_predictions.csv",index=False)
if __name__=="__main__":main()
