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

## @brief Compare the candidates on validation accuracy and test the best once.
#  @return Tuple (results, best model name, test predictions).
def compare():
    X,y,tr,va,te=split()
    models=candidates()
    rows=[]
    for name,m in models.items():
        m.fit(X[tr],y[tr])
        rows.append([name,m.score(X[tr],y[tr]),m.score(X[va],y[va])])
    results=pd.DataFrame(rows,columns=["model","train_accuracy","validation_accuracy"])
    best=results.loc[results.validation_accuracy.idxmax(),"model"]
    dev=np.r_[tr,va]; m=models[best].fit(X[dev],y[dev])
    pred=m.predict(X[te])
    predictions=pd.DataFrame({"image_index":te,"actual":y[te],"predicted":pred})
    return results,best,predictions

## @brief Run the Chapter 16 SVM and naive Bayes project and print the results.
def main():
    results,best,p=compare()
    print(results.to_string(index=False)); print(best)
    print("Test accuracy:",accuracy_score(p.actual,p.predicted))
    print("Test macro F1:",f1_score(p.actual,p.predicted,average="macro"))
    results.to_csv(HERE/"validation_results.csv",index=False)
    p.to_csv(HERE/"test_predictions.csv",index=False)

if __name__=="__main__":main()
