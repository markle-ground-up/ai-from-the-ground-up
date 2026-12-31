# SPDX-License-Identifier: MIT
## @file evaluate_regression.py
# @brief AI from the Ground Up - Chapter 12.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Compare models with validation MAE; evaluate the winner on held-out test."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression,Ridge,Lasso
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler,PolynomialFeatures
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
from property_models import generate,split,FEATURES,TARGET
HERE=Path(__file__).resolve().parent
## @brief Create the candidate models: baseline, linear, quadratic, boosting and ridge.
#  @return Dict of model name to unfitted model.
def candidates():
    models={"mean baseline":DummyRegressor(),"linear":LinearRegression(),
      "quadratic":make_pipeline(StandardScaler(),PolynomialFeatures(2,include_bias=False),LinearRegression()),
      "boosting":GradientBoostingRegressor(random_state=42,n_estimators=100,max_depth=2,learning_rate=.05)}
    for a in [.1,1.,10.]:
        models[f"ridge degree 5 alpha={a:g}"]=make_pipeline(StandardScaler(),PolynomialFeatures(5,include_bias=False),StandardScaler(),Ridge(alpha=a))
    for a in [.1,1.,10.]:
        models[f"lasso degree 5 alpha={a:g}"]=make_pipeline(StandardScaler(),PolynomialFeatures(5,include_bias=False),StandardScaler(),Lasso(alpha=a,max_iter=100000,tol=1e-3))
    return models
## @brief Calculate MAE, RMSE and R squared.
#  @param y  Observed values.
#  @param p  Predicted values.
#  @return Dict with mae, rmse and r2.
def metrics(y,p):
    return {"mae":float(mean_absolute_error(y,p)),"rmse":float(np.sqrt(mean_squared_error(y,p))),"r2":float(r2_score(y,p))}
## @brief Calculate adjusted R squared.
#  @param r2  R squared.
#  @param n   Number of observations.
#  @param p   Number of predictors.
#  @return Adjusted R squared.
#  @throws ValueError unless n > p + 1 and p >= 0.
def adjusted_r2(r2, n, p):
    if n <= p + 1 or p < 0:
        raise ValueError("Require n > p + 1 and p >= 0")
    return 1 - (1 - r2)*(n - 1)/(n - p - 1)
## @brief Choose a model on validation error, refit it and test it once.
#  @param d  Property DataFrame.
#  @return Tuple (results table, winning model name, test metrics, test rows with predictions).
def compare(d):
    train,val,test=split(d); rows=[]; ms=candidates()
    for name,m in ms.items():
        m.fit(train[FEATURES],train[TARGET])
        tr=metrics(train[TARGET],m.predict(train[FEATURES]))
        va=metrics(val[TARGET],m.predict(val[FEATURES]))
        rows.append({"model":name,**{"train_"+k:v for k,v in tr.items()},**{"val_"+k:v for k,v in va.items()}})
    table=pd.DataFrame(rows).sort_values("val_mae")
    winner=table.iloc[0]["model"]
    dev=pd.concat([train,val]); final=clone(ms[winner]).fit(dev[FEATURES],dev[TARGET])
    p=final.predict(test[FEATURES]); result=metrics(test[TARGET],p)
    return table,winner,result,test.assign(prediction=p)
## @brief Fit a line by gradient descent on the centered toy data.
#  @param steps  Number of updates.
#  @param eta    Learning rate.
#  @return Tuple (intercept, slope, array of losses).
def descent(steps=200,eta=.1):
    x=np.array([-1.,0.,1.]); y=np.array([31.,39.,51.]); b,w=0.,0.; hist=[]
    for _ in range(steps):
        r=b+w*x-y; hist.append(np.mean(r*r))
        b,w=b-eta*2*r.mean(),w-eta*2*np.mean(r*x)
    hist.append(np.mean((b+w*x-y)**2))
    return b,w,np.array(hist)
## @brief Run the Chapter 12 evaluation project and print the results.
def main():
    d=generate();d.to_csv(HERE/"synthetic_properties.csv",index=False);d=pd.read_csv(HERE/"synthetic_properties.csv")
    table,winner,result,p=compare(d)
    print(table[["model","train_mae","val_mae","val_rmse","val_r2"]].to_string(index=False,float_format=lambda x:f"{x:.4f}"))
    print("Selected:",winner,"Test:",result)
    for label, r2, p_count in [("A",.85,2),("B",.855,5),("C",.86,15)]:
        print(label, "adjusted R2:", round(adjusted_r2(r2,100,p_count),6))
    b,w,h=descent();print("Gradient descent:",b,w,"Initial/final MSE:",h[0],h[-1])
    table.to_csv(HERE/"validation_comparison.csv",index=False);p.to_csv(HERE/"heldout_predictions.csv",index=False)
if __name__=="__main__":main()
