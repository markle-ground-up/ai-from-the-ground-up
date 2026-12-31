# SPDX-License-Identifier: MIT
## @file logistic_project.py
# @brief AI from the Ground Up - Chapter 13.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Binary synthetic inspection classification; no real equipment diagnosis."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score,confusion_matrix,log_loss
HERE=Path(__file__).resolve().parent
FEATURES=["load_percent","vibration_mm_s"]
## @brief Calculate the logistic sigmoid without overflow.
#  @param z  Scalar or array of scores.
#  @return Values between 0 and 1.
def sigmoid(z):
    z=np.asarray(z,dtype=float)
    return np.exp(-np.logaddexp(0,-z))
## @brief Generate 240 synthetic inspection records with logistic labels.
#  @return DataFrame of readings and inspection classes.
def generate():
    rng=np.random.default_rng(42);n=240
    load=rng.uniform(20,100,n); vibration=rng.uniform(.5,3.5,n)
    p=sigmoid(-4.5+.035*load+1.15*vibration)
    labels=rng.binomial(1,p)
    return pd.DataFrame({"reading_id":np.arange(1,n+1),"load_percent":load,
      "vibration_mm_s":vibration,"inspection_class":labels})
## @brief Split the data with stratification and fit a scaled logistic regression.
#  @param d  Inspection DataFrame.
#  @return Tuple (fitted pipeline, train, test).
def fit(d):
    train,test=train_test_split(d,test_size=.25,random_state=42,stratify=d.inspection_class)
    m=make_pipeline(StandardScaler(),LogisticRegression(C=1,max_iter=1000))
    m.fit(train[FEATURES],train.inspection_class)
    return m,train,test
## @brief Run the Chapter 13 logistic regression project and print the results.
def main():
    d=generate();d.to_csv(HERE/"synthetic_inspection.csv",index=False)
    m,tr,te=fit(d)
    print("Split:",len(tr),len(te),"Classes:",d.inspection_class.value_counts().sort_index().to_dict())
    for name,part in [("train",tr),("test",te)]:
        probs=m.predict_proba(part[FEATURES])[:,1]; pred=(probs>=.5).astype(int)
        print(name,"accuracy",accuracy_score(part.inspection_class,pred),"log loss",log_loss(part.inspection_class,probs),"matrix",confusion_matrix(part.inspection_class,pred,labels=[0,1]).tolist())
        part.assign(prob_class1=probs,predicted_class=pred).to_csv(HERE/(name+"_predictions.csv"),index=False)
    print("Class order:",m[-1].classes_,"weights",m[-1].coef_[0],"intercept",m[-1].intercept_)
    p=m.predict_proba(pd.DataFrame([[60,2.0]],columns=FEATURES))[0]
    print("New sample:",p)
if __name__=="__main__":main()
