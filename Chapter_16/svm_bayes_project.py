# SPDX-License-Identifier: MIT
## @file svm_bayes_project.py
# @brief AI from the Ground Up - Chapter 16.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Compare SVMs and Gaussian naive Bayes on a fixed digits teaching benchmark."""
import numpy as np
import pandas as pd
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, f1_score
from pathlib import Path
HERE = Path(__file__).resolve().parent

## @brief Load the digits dataset and split its indices 60/20/20 with stratification.
#  @return Tuple (X, y, train, validation and test indices).
def split():
    X,y=load_digits(return_X_y=True)
    dev,te=train_test_split(np.arange(len(y)),test_size=.2,stratify=y,random_state=42)
    tr,va=train_test_split(dev,test_size=.25,stratify=y[dev],random_state=42)
    return X,y,tr,va,te

## @brief Create the naive Bayes and SVM candidates.
#  @return Dict of model name to unfitted model.
def candidates():
    return {"Gaussian NB":GaussianNB(),
        "Linear SVM":make_pipeline(StandardScaler(),SVC(kernel="linear",C=1)),
        "RBF SVM C=1":make_pipeline(StandardScaler(),SVC(kernel="rbf",C=1)),
        "RBF SVM C=10":make_pipeline(StandardScaler(),SVC(kernel="rbf",C=10))}

## @brief Preference order for breaking validation ties: simpler model first.
#  @details A linear boundary is simpler and cheaper to inspect than an RBF
#           kernel machine, and C=1 regularizes more than C=10, so on an exact
#           validation tie the earlier model in this list is selected. This is
#           a stated rule, not an accident of row order.
PREFERENCE=["Gaussian NB","Linear SVM","RBF SVM C=1","RBF SVM C=10"]

## @brief Choose the best model by validation accuracy, breaking ties explicitly.
#  @param results  Results table with model and validation_accuracy columns.
#  @return Tuple (best model name, list of models tied at the top accuracy).
def choose_best(results):
    top=results.validation_accuracy.max()
    tied=[name for name in PREFERENCE
          if ((results.model==name)&(results.validation_accuracy==top)).any()]
    return tied[0],tied

## @brief Compare the candidates on validation accuracy and test the best once.
#  @return Tuple (results, best model name, test predictions).
def compare():
    X,y,tr,va,te=split()
    models=candidates()
    rows=[]
    for name,m in models.items():
        m.fit(X[tr],y[tr]);val_acc=m.score(X[va],y[va])
        rows.append([name,m.score(X[tr],y[tr]),val_acc,int(round(val_acc*len(va)))])
    results=pd.DataFrame(rows,columns=["model","train_accuracy","validation_accuracy","validation_correct"])
    best,tied=choose_best(results)
    dev=np.r_[tr,va]; m=models[best].fit(X[dev],y[dev])
    pred=m.predict(X[te])
    predictions=pd.DataFrame({"image_index":te,"actual":y[te],"predicted":pred})
    return results,best,predictions

## @brief Run the Chapter 16 SVM and naive Bayes project and print the results.
def main():
    results,best,p=compare()
    print(results.to_string(index=False))
    _,tied=choose_best(results);top=int(results.validation_correct.max());n_val=len(split()[3])
    # Computed from the results (1 January 2027) rather than written in advance.
    top3=sorted(results.validation_correct,reverse=True)[:3];span=int(top3[0]-top3[-1])
    if len(tied)>1:
        print(f"Tie: {' and '.join(tied)} each get {top}/{n_val} validation images correct; "
              f"the top three span {span} image{'s' if span!=1 else ''}, so validation cannot distinguish them. "
              f"Selected {best} because it comes first in the stated preference order "
              f"({', '.join(PREFERENCE)}), not because it scored higher.")
    else:
        print(f"Selected {best} with {top}/{n_val} validation images correct "
              f"(the top three span {span} image{'s' if span!=1 else ''}).")
    print("Test accuracy:",accuracy_score(p.actual,p.predicted),
          f"({int((p.actual==p.predicted).sum())}/{len(p)})")
    print("Test macro F1:",f1_score(p.actual,p.predicted,average="macro"))
    results.to_csv(HERE/"validation_results.csv",index=False)
    p.to_csv(HERE/"test_predictions.csv",index=False)

if __name__=="__main__":main()
