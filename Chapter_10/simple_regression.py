# SPDX-License-Identifier: MIT
## @file simple_regression.py
# @brief AI from the Ground Up - Chapter 10.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Fit simple least squares by hand and with scikit-learn."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
HERE=Path(__file__).resolve().parent
## @brief Fit a simple linear regression with the closed-form formulas.
#  @param x  Input values.
#  @param y  Target values, same length.
#  @return Tuple (intercept b, slope w).
#  @throws ValueError if the data are unpaired, too short or have constant x.
def fit_manual(x,y):
    x,y=np.asarray(x,dtype=float),np.asarray(y,dtype=float)
    if x.ndim!=1 or y.ndim!=1 or x.shape!=y.shape or len(x)<2:
        raise ValueError("Paired one-dimensional arrays required")
    if not (np.isfinite(x).all() and np.isfinite(y).all()):  # input check added 1 January 2027
        raise ValueError("Finite values required")
    dx=x-x.mean()
    if np.dot(dx,dx)==0: raise ValueError("Slope not identifiable")
    w=np.dot(dx,y-y.mean())/np.dot(dx,dx)
    return y.mean()-w*x.mean(),w
## @brief Calculate MAE, RMSE and R squared.
#  @param y  Observed values.
#  @param p  Predicted values.
#  @return Dict with MAE, RMSE and R2.
def metrics(y,p):
    return {"MAE":float(mean_absolute_error(y,p)),"RMSE":float(np.sqrt(mean_squared_error(y,p))),"R2":float(r2_score(y,p))}
## @brief Run the toy example and the motor regression, print coefficients and metrics, and save the prediction CSV files.
#  @return Tuple (fitted model, train rows, test rows).
def run():
    x=np.array([25,50,75]); y=np.array([31,39,51])
    b,w=fit_manual(x,y)
    print("Toy b,w:",b,w,"SSE:",np.sum((y-b-w*x)**2))
    d=pd.read_csv(HERE/"motor_readings.csv")
    repeat=((d.reading_id-1)%16)//4
    train=d.loc[repeat<3].copy(); test=d.loc[repeat==3].copy()
    X=train[["load_percent"]]; model=LinearRegression().fit(X,train.observed_temp_c)
    b,w=fit_manual(X.load_percent,train.observed_temp_c)
    print("Motor b,w:",b,w)
    for name,part in [("Train",train),("Test",test)]:
        p=model.predict(part[["load_percent"]])
        print(name,metrics(part.observed_temp_c,p))
        part.assign(predicted_temp_c=p,residual_c=part.observed_temp_c-p).to_csv(HERE/(name.lower()+"_predictions.csv"),index=False)
    return model,train,test
if __name__=="__main__": run()
