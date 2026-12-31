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
    p=np.asarray(counts,dtype=float)/sum(counts)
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
## @brief Compare the candidates on validation accuracy and test the winner once.
#  @return Tuple (results, winner, test accuracy, confusion matrix, test predictions).
def compare():
    d,tr,val,test=split();models=candidates();rows=[]
    for name,m in models.items():
        m.fit(d.data[tr],d.target[tr])
        rows.append({"model":name,"train_accuracy":m.score(d.data[tr],d.target[tr]),"val_accuracy":m.score(d.data[val],d.target[val])})
    results=pd.DataFrame(rows).sort_values("val_accuracy",ascending=False,kind="stable")
    winner=results.iloc[0].model;dev=np.r_[tr,val];m=models[winner].fit(d.data[dev],d.target[dev]);p=m.predict(d.data[test])
    return results,winner,accuracy_score(d.target[test],p),confusion_matrix(d.target[test],p,labels=range(10)),pd.DataFrame({"image_index":test,"actual":d.target[test],"predicted":p})
## @brief Run the Chapter 15 tree project and print the results.
def main():
    d,tr,val,test=split();print(d.data.shape,d.images.shape,"Split",len(tr),len(val),len(test))
    results,winner,acc,cm,p=compare();print(results.to_string(index=False,float_format=lambda v:f"{v:.4f}"))
    print("Winner:",winner,"test accuracy",acc);print(cm)
    results.to_csv(HERE/"validation_results.csv",index=False);p.to_csv(HERE/"test_predictions.csv",index=False)
if __name__=="__main__":main()
