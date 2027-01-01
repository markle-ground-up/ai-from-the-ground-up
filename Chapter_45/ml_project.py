# SPDX-License-Identifier: MIT
## @file ml_project.py
# @brief AI from the Ground Up - Chapter 45.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Original mixed-type synthetic component data and fitted sklearn pipelines."""
import warnings
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.feature_selection import VarianceThreshold
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import f1_score,confusion_matrix
from sklearn.model_selection import train_test_split,StratifiedKFold,GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder,StandardScaler
NUM=["width","resistance","constant"];CAT=["batch_type"]
## @brief Generate a synthetic mixed-type dataset with missing values.
#  @param n     Number of rows.
#  @param seed  Random seed.
#  @return Tuple (X DataFrame, y).
def dataset(n=600,seed=45):
    r=np.random.default_rng(seed)
    x=r.normal(0,1,n);v=r.normal(0,1,n);c=r.choice(["A","B","C"],n)
    y=(1.2*x-.9*v+.65*(c=="B")-.3*(c=="C")+r.normal(0,.8,n)>0).astype(int)
    X=pd.DataFrame({"width":20+2*x,"resistance":100+15*v,"constant":1.0,"batch_type":c})
    X.loc[r.choice(n,30,replace=False),"width"]=np.nan
    return X,y
## @brief Build the preprocessing, selection and model pipeline.
#  @param model  scikit-learn estimator.
#  @return Pipeline.
def make_pipe(model):
    pre=ColumnTransformer([
       ("num",Pipeline([("impute",SimpleImputer(strategy="median")),("scale",StandardScaler())]),NUM),
       ("cat",OneHotEncoder(handle_unknown="ignore"),CAT)])
    return Pipeline([("pre",pre),("select",VarianceThreshold()),("model",model)])
## @brief Tune models by cross-validation and test the best once.
#  @return Tuple (search, train indices, test indices, y, test predictions, baseline predictions).
def experiment():
    X,y=dataset()
    tr,te=train_test_split(np.arange(len(y)),test_size=.2,random_state=45,stratify=y)
    cv=StratifiedKFold(n_splits=4,shuffle=True,random_state=45)
    search=GridSearchCV(make_pipe(LogisticRegression(max_iter=500)),[
        {"model":[LogisticRegression(max_iter=500)],"model__C":[.1,1,10]},
        {"model":[MLPClassifier(hidden_layer_sizes=(12,8),solver="lbfgs",max_iter=500,random_state=45)],"model__alpha":[.1,1.0]}],
        cv=cv,scoring="f1_macro",n_jobs=1)
    search.fit(X.iloc[tr],y[tr])
    pred=search.predict(X.iloc[te])
    dummy=DummyClassifier(strategy="most_frequent").fit(X.iloc[tr],y[tr])
    return search,tr,te,y,pred,dummy.predict(X.iloc[te])
## @brief Run the Chapter 45 experiment and print the results.
def main():
    s,tr,te,y,pred,base=experiment()
    print("train/test",len(tr),len(te))
    for m,v in zip(s.cv_results_["params"],s.cv_results_["mean_test_score"]):
        print(type(m["model"]).__name__,{k:v2 for k,v2 in m.items() if k!="model"},round(v,4))
    print("selected",type(s.best_estimator_.named_steps["model"]).__name__,round(s.best_score_,4))
    print("test macro F1",round(f1_score(y[te],pred,average="macro"),4))
    print("dummy macro F1",round(f1_score(y[te],base,average="macro"),4))
    print("confusion matrix",confusion_matrix(y[te],pred).tolist())
    fold_note(s)
## @brief Print fold-to-fold variation and the top-two margin (added 1 January 2027).
#  The worksheet asks for fold variation; a mean alone can crown a near-tie.
#  @param s  Fitted GridSearchCV.
def fold_note(s):
    r=s.cv_results_;order=np.argsort(-r["mean_test_score"])
    print("fold variation (mean +/- SD over 4 folds):")
    for i in range(len(r["params"])):
        m=r["params"][i]
        print(f"  {type(m['model']).__name__} {dict((k,v) for k,v in m.items() if k!='model')} "
              f"{r['mean_test_score'][i]:.4f} +/- {r['std_test_score'][i]:.4f}")
    a,b=order[0],order[1];margin=r["mean_test_score"][a]-r["mean_test_score"][b]
    tied=margin<r["std_test_score"][a]/np.sqrt(4)
    print(f"top-two margin {margin:.4f} against a standard error of {r['std_test_score'][a]/np.sqrt(4):.4f} -- "
          + ("a near-tie: the selection is nominal." if tied else "larger than one standard error."))
if __name__=="__main__":main()
