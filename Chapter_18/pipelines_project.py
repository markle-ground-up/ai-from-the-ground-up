# SPDX-License-Identifier: MIT
## @file pipelines_project.py
# @brief AI from the Ground Up - Chapter 18.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Tune a leakage-aware pipeline; compare supervised and semi-supervised learning."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split, StratifiedKFold, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.semi_supervised import SelfTrainingClassifier
from sklearn.metrics import f1_score,accuracy_score
HERE=Path(__file__).resolve().parent

## @brief Generate a three-class dataset and insert missing values.
#  @return Tuple (X, y).
def data():
    X,y=make_classification(n_samples=600,n_features=6,n_informative=4,n_redundant=0,
      n_classes=3,n_clusters_per_class=1,weights=[.5,.3,.2],class_sep=1.1,random_state=18)
    rng=np.random.default_rng(18)
    X[:,0]*=100; X[:,1]*=.01
    X[rng.random(X.shape)<.05]=np.nan
    return X,y

## @brief Build the impute, scale and SVM pipeline.
#  @return scikit-learn Pipeline.
def pipeline():
    return Pipeline([("imputer",SimpleImputer(strategy="median")),
        ("scale",StandardScaler()),("model",SVC())])

## @brief Split the data 80/20 with stratification.
#  @return Tuple (X train, X test, y train, y test).
def split():
    X,y=data()
    return train_test_split(X,y,test_size=.2,stratify=y,random_state=42)

## @brief Tune the pipeline with stratified 5-fold grid search and test the best once.
#  @return Tuple (CV results, best parameters, best CV macro F1, test macro F1, test accuracy).
def tune():
    Xtr,Xte,ytr,yte=split()
    cv=StratifiedKFold(n_splits=5,shuffle=True,random_state=42)
    grid=[{"model__kernel":["linear"],"model__C":[.1,1,10]},
          {"model__kernel":["rbf"],"model__C":[.1,1,10],"model__gamma":["scale",.1,1]}]
    search=GridSearchCV(pipeline(),grid,scoring="f1_macro",cv=cv,refit=True,return_train_score=True)
    search.fit(Xtr,ytr)
    r=pd.DataFrame(search.cv_results_)[["params","mean_test_score","std_test_score","mean_train_score","rank_test_score"]]
    p=search.predict(Xte)
    return r,search.best_params_,search.best_score_,f1_score(yte,p,average="macro"),accuracy_score(yte,p)

## @brief Quantify the gap between the top two grid configurations.
#  @details A grid search always returns a "best" row, even when the lead is
#           far smaller than fold-to-fold variation. This reports the margin
#           next to the fold standard deviations and the one-standard-error
#           band (best mean CV score minus its standard error across folds):
#           every configuration inside that band is effectively tied with the
#           nominal winner.
#  @param r         CV results table from tune().
#  @param n_splits  Number of CV folds.
#  @return Dict with margin, fold SDs, one-SE threshold and tied configurations.
def margin_report(r,n_splits=5):
    ranked=r.sort_values("rank_test_score").reset_index(drop=True)
    best,second=ranked.iloc[0],ranked.iloc[1]
    threshold=best["mean_test_score"]-best["std_test_score"]/np.sqrt(n_splits)
    tied=ranked[ranked["mean_test_score"]>=threshold]
    return {"margin":float(best["mean_test_score"]-second["mean_test_score"]),
            "best_std":float(best["std_test_score"]),"second_std":float(second["std_test_score"]),
            "second_params":second["params"],"one_se_threshold":float(threshold),
            "tied_params":list(tied["params"])}
## @brief Compare a model trained on 25% of the labels with self-training on the rest.
#  @return Tuple (labeled count, pseudo-labeled count, baseline test macro F1, self-training test macro F1).
def semi_supervised():
    Xtr,Xte,ytr,yte=split()
    # Keep only 25% of development labels; stratify to retain every class.
    labeled,_=train_test_split(np.arange(len(ytr)),train_size=.25,stratify=ytr,random_state=31)
    partial=np.full(len(ytr),-1);partial[labeled]=ytr[labeled]
    ## @brief Build the impute, scale and logistic regression pipeline.
    #  @return scikit-learn Pipeline.
    def base():
        return Pipeline([("imputer",SimpleImputer(strategy="median")),
          ("scale",StandardScaler()),("model",LogisticRegression(max_iter=1000))])
    baseline=base().fit(Xtr[labeled],ytr[labeled])
    self_train=SelfTrainingClassifier(base(),threshold=.85,max_iter=10).fit(Xtr,partial)
    return len(labeled),int(np.sum((partial==-1)&(self_train.transduction_!=-1))),f1_score(yte,baseline.predict(Xte),average="macro"),f1_score(yte,self_train.predict(Xte),average="macro")

## @brief Run the Chapter 18 pipeline project and print the results.
def main():
    r,b,cv,f,a=tune()
    print(r.sort_values("rank_test_score").to_string(index=False))
    m=margin_report(r)
    print(f"Margin: the nominal best leads {m['second_params']} by {m['margin']:.6f} CV macro F1, "
          f"against fold SDs of {m['best_std']:.4f} and {m['second_std']:.4f} -- "
          + ("effectively tied. " if m['margin']<min(m['best_std'],m['second_std']) else "a lead larger than the fold spread. ")
          + f"{len(m['tied_params'])} configuration{'s lie' if len(m['tied_params'])!=1 else ' lies'} within one standard error of the best "
          f"(>= {m['one_se_threshold']:.4f})"
          # Computed from the results (1 January 2027) rather than written in advance.
          + (", including simpler linear-kernel models; a one-standard-error rule would prefer one of those on simplicity grounds."
             if any(p.get('model__kernel')=='linear' for p in m['tied_params']) else "."))
    print("Best (nominal):",b,"CV macro F1:",cv,"Test macro F1:",f,"Test accuracy:",a,
          f"({int(round(a*120))}/120)")
    print("Semi-supervised (known,pseudo-labels,baseline F1,self-training F1):",semi_supervised())
    r.to_csv(HERE/"grid_results.csv",index=False)
    X,y=data();d=pd.DataFrame(X,columns=[f"feature_{i}" for i in range(X.shape[1])]);d["class"]=y
    d.to_csv(HERE/"synthetic_components.csv",index=False)
if __name__=="__main__":main()
