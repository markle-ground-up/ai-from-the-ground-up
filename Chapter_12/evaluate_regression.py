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
from sklearn.model_selection import train_test_split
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
## @brief Quantify how close the top two models are, and how much that gap moves.
#  @details The nominal winner can lead by far less than split-to-split noise.
#           This refits only the top two candidates: on the original split it
#           reports the validation-MAE margin and the paired standard error of
#           the per-row absolute-error difference, and across 20 repeated
#           training/validation splits of the development rows only (seeds 0-19;
#           the reserved test rows are never used) each model's mean/SD validation MAE and how
#           often the nominal winner actually has the lower validation MAE.
#  @param d      Property DataFrame.
#  @param table  Results table from compare(), sorted by validation MAE.
#  @return Dict describing the margin and its variability.
def margin_report(d,table):
    first,second=table.iloc[0]["model"],table.iloc[1]["model"]
    train,val,test=split(d); errors={}
    for name in (first,second):
        m=candidates()[name].fit(train[FEATURES],train[TARGET])
        errors[name]=np.abs(val[TARGET].to_numpy()-m.predict(val[FEATURES]))
    diff=errors[first]-errors[second]
    repeated={first:[],second:[]}
    # Resample only the training and validation rows: the reserved test rows never
    # enter model comparison (corrected 1 January 2027).
    dev=pd.concat([train,val])
    for seed in range(20):
        tr,va=train_test_split(dev,test_size=len(val)/len(dev),random_state=seed)
        for name in (first,second):
            m=candidates()[name].fit(tr[FEATURES],tr[TARGET])
            repeated[name].append(mean_absolute_error(va[TARGET],m.predict(va[FEATURES])))
    return {"first":first,"second":second,"val_rows":len(val),
            "margin":float(table.iloc[1]["val_mae"]-table.iloc[0]["val_mae"]),
            "paired_se":float(diff.std(ddof=1)/np.sqrt(len(diff))),
            "repeated_mean":{k:float(np.mean(v)) for k,v in repeated.items()},
            "repeated_sd":{k:float(np.std(v,ddof=1)) for k,v in repeated.items()},
            "first_wins":int(sum(a<b for a,b in zip(repeated[first],repeated[second]))),
            "splits":20,"terms":{name:n_terms(name,train) for name in (first,second)}}
## @brief Count the fitted coefficients of a candidate (added 1 January 2027).
#  @param name   Candidate name.
#  @param train  Training rows.
#  @return Number of coefficients (including any a lasso sets to zero), or None without coef_.
def n_terms(name,train):
    m=candidates()[name].fit(train[FEATURES],train[TARGET])
    coef=getattr(m[-1] if hasattr(m,"steps") else m,"coef_",None)
    return None if coef is None else int(np.size(coef))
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
    r=margin_report(d,table)
    print(f"Margin: {r['first']} leads {r['second']} by {r['margin']:.4f} validation MAE on "
          f"{r['val_rows']} rows (paired SE {r['paired_se']:.4f}) -- "
          + ("a tie, not a clear win." if r['margin']<2*r['paired_se'] else "larger than twice its standard error."))
    print(f"Repeated splits ({r['splits']} seeds): " + "; ".join(
        f"{name} MAE {r['repeated_mean'][name]:.4f} +/- {r['repeated_sd'][name]:.4f}"
        for name in (r['first'],r['second'])) +
        f"; {r['first']} is lower in {r['first_wins']}/{r['splits']} splits.")
    t=r["terms"];tied=r['margin']<2*r['paired_se']
    note="nominal winner"
    if tied and None not in t.values():
        simpler=min(t,key=t.get)
        note+=(f"; also the simpler of the tied pair -- {t[r['first']]} versus {t[r['second']]} polynomial coefficients"
               if simpler==r['first'] else f"; but {r['second']} is within noise and simpler ({t[r['second']]} versus {t[r['first']]} polynomial coefficients)")
    print("Selected:",winner,f"({note}) Test:",result)
    for label, r2, p_count in [("A",.85,2),("B",.855,5),("C",.86,15)]:
        print(label, "adjusted R2:", round(adjusted_r2(r2,100,p_count),6))
    b,w,h=descent();print("Gradient descent:",b,w,"Initial/final MSE:",h[0],h[-1])
    table.to_csv(HERE/"validation_comparison.csv",index=False);p.to_csv(HERE/"heldout_predictions.csv",index=False)
if __name__=="__main__":main()
