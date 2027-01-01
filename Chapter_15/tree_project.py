# SPDX-License-Identifier: MIT
## @file tree_project.py
# @brief AI from the Ground Up - Chapter 15.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Compare tree depth and forest size on scikit-learn's bundled digits dataset."""
from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score,confusion_matrix
HERE=Path(__file__).resolve().parent
## @brief Calculate Gini impurity from class counts.
#  @param counts  Number of examples in each class.
#  @return Gini impurity.
def gini(counts):
    c=np.asarray(counts,dtype=float)
    if c.ndim!=1 or c.size==0 or (c<0).any() or not np.isfinite(c).all() or c.sum()==0:  # input check added 1 January 2027
        raise ValueError("gini needs non-negative finite counts with a positive total")
    p=c/c.sum()
    return 1-np.dot(p,p)
## @brief Load the digits dataset and split its indices 60/20/20 with stratification.
#  @return Tuple (dataset, train indices, validation indices, test indices).
def split():
    d=load_digits();X=d.data;y=d.target
    dev,test=train_test_split(np.arange(len(y)),test_size=.2,random_state=42,stratify=y)
    tr,val=train_test_split(dev,test_size=.25,random_state=42,stratify=y[dev])
    return d,tr,val,test
## @brief Create the decision tree and random forest candidates.
#  @return Dict of model name to unfitted model.
def candidates():
    return {**{f"tree depth {depth}":DecisionTreeClassifier(max_depth=depth,random_state=42) for depth in [2,5,10,None]},
            **{f"forest {n} trees":RandomForestClassifier(n_estimators=n,max_features="sqrt",random_state=42,n_jobs=1) for n in [10,50,100]}}
## @brief Preference order for breaking validation ties: simpler/cheaper first.
PREFERENCE=["tree depth 2","tree depth 5","tree depth 10","tree depth None",
            "forest 10 trees","forest 50 trees","forest 100 trees"]
## @brief Choose the winner by validation accuracy, breaking ties explicitly.
#  @details Ties (and only exact ties) go to the simpler/cheaper model in
#           PREFERENCE order, never silently to whichever row happens to be
#           listed first.
#  @param results  Results table with model and val_accuracy columns.
#  @return Winning model name.
def choose_winner(results):
    return max(results.itertuples(),key=lambda r:(r.val_accuracy,-PREFERENCE.index(r.model))).model
## @brief Compare the candidates on validation accuracy and test the winner once.
#  @return Tuple (results, winner, test accuracy, confusion matrix, test predictions).
def compare():
    d,tr,val,test=split();models=candidates();rows=[]
    for name,m in models.items():
        m.fit(d.data[tr],d.target[tr]);val_acc=m.score(d.data[val],d.target[val])
        rows.append({"model":name,"train_accuracy":m.score(d.data[tr],d.target[tr]),
                     "val_accuracy":val_acc,"val_correct":int(round(val_acc*len(val)))})
    results=pd.DataFrame(rows).sort_values("val_accuracy",ascending=False,kind="stable")
    winner=choose_winner(results);dev=np.r_[tr,val];m=models[winner].fit(d.data[dev],d.target[dev]);p=m.predict(d.data[test])
    return results,winner,accuracy_score(d.target[test],p),confusion_matrix(d.target[test],p,labels=range(10)),pd.DataFrame({"image_index":test,"actual":d.target[test],"predicted":p})
## @brief Validation correct-counts for two forest sizes across a few seeds.
#  @details Shows whether a one-image margin survives reseeding the forest.
#  @param sizes  Forest sizes to check.
#  @param seeds  Random states to try.
#  @return Dict of forest size to list of validation correct-counts.
def forest_seed_check(sizes=(50,100),seeds=(0,1,2)):
    d,tr,val,test=split();out={}
    for n in sizes:
        out[n]=[]
        for seed in seeds:
            m=RandomForestClassifier(n_estimators=n,max_features="sqrt",random_state=seed,n_jobs=1)
            m.fit(d.data[tr],d.target[tr]);out[n].append(int(round(m.score(d.data[val],d.target[val])*len(val))))
    return out
## @brief Run the Chapter 15 tree project and print the results.
def main():
    d,tr,val,test=split();print(d.data.shape,d.images.shape,"Split",len(tr),len(val),len(test))
    results,winner,acc,cm,p=compare();print(results.to_string(index=False,float_format=lambda v:f"{v:.4f}"))
    top,second=results.iloc[0],results.iloc[1]
    gap=int(top.val_correct-second.val_correct);checks=forest_seed_check()
    noise=max(np.std(c,ddof=1) for c in checks.values())
    # The verdict is computed from the results (1 January 2027), not written in advance.
    verdict=(f"within the seed-to-seed spread of the forests (SD up to {noise:.1f} images), so this is "
             f"noise, not a meaningful win; on an exact tie the stated preference order would choose "
             f"{min((top.model,second.model),key=PREFERENCE.index)}"
             if gap<=2*noise else "larger than twice the seed-to-seed spread of the forests")
    print(f"Margin: {top.model} leads {second.model} by {gap} "
          f"validation image(s) ({int(top.val_correct)}/{len(val)} vs {int(second.val_correct)}/{len(val)}) "
          f"-- {verdict}.")
    for n,counts in checks.items():
        print(f"forest {n} trees, validation correct across seeds 0-2: {counts} "
              f"(mean {np.mean(counts):.1f}, SD {np.std(counts,ddof=1):.1f})")
    print("Winner:",winner,"test accuracy",acc,f"({int(round(acc*len(test)))}/{len(test)})");print(cm)
    results.to_csv(HERE/"validation_results.csv",index=False);p.to_csv(HERE/"test_predictions.csv",index=False)
if __name__=="__main__":main()
