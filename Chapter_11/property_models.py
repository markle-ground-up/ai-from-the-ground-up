# SPDX-License-Identifier: MIT
## @file property_models.py
# @brief AI from the Ground Up - Chapter 11.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Synthetic property-price exercise, not real valuation data."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures,StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_absolute_error,mean_squared_error
HERE=Path(__file__).resolve().parent
FEATURES=["area_m2","age_years","distance_km"]
TARGET="price_thousands"
## @brief Generate 240 synthetic property records with a curved price relationship.
#  @return DataFrame of properties.
def generate():
    rng=np.random.default_rng(42); n=240
    area=rng.uniform(45,220,n); age=rng.uniform(0,60,n); distance=rng.uniform(1,25,n)
    price=100+2.1*area+.012*(area-100)**2-1.2*age-4*distance+rng.normal(0,18,n)
    return pd.DataFrame({"property_id":np.arange(1,n+1),"area_m2":area,
      "age_years":age,"distance_km":distance,"price_thousands":price})
## @brief Split the data 60/20/20 into training, validation and test sets.
#  @param d  Property DataFrame.
#  @return Tuple (train, validation, test).
def split(d):
    dev,test=train_test_split(d,test_size=.2,random_state=42)
    train,val=train_test_split(dev,test_size=.25,random_state=42)
    return train,val,test
## @brief Build a scaled polynomial regression pipeline.
#  @param degree  Polynomial degree.
#  @return scikit-learn Pipeline.
def poly(degree):
    return make_pipeline(StandardScaler(),PolynomialFeatures(degree=degree,include_bias=False),LinearRegression())
## @brief Create the four candidate regression models.
#  @return Dict of model name to unfitted model.
def models():
    return {"area only":LinearRegression(),"multiple linear":LinearRegression(),
            "quadratic":poly(2),"degree 5":poly(5)}
## @brief Fit each candidate and record its training and validation errors.
#  @param d  Property DataFrame.
#  @return Tuple (results DataFrame, train, validation, test).
def evaluate(d):
    train,val,test=split(d); rows=[]
    for name,m in models().items():
        features=["area_m2"] if name=="area only" else FEATURES
        m.fit(train[features],train[TARGET])
        rows.append({"model":name,"train_mae":mean_absolute_error(train[TARGET],m.predict(train[features])),
                     "validation_mae":mean_absolute_error(val[TARGET],m.predict(val[features]))})
    return pd.DataFrame(rows),train,val,test
## @brief Generate the data, compare the models and print the results.
def main():
    d=generate();d.to_csv(HERE/"synthetic_properties.csv",index=False)
    # Re-read serialized values for repeatable downstream use.
    d=pd.read_csv(HERE/"synthetic_properties.csv")
    results,train,val,test=evaluate(d)
    print("Split:",len(train),len(val),len(test))
    print(results.to_string(index=False,float_format=lambda v:f"{v:.4f}"))
    A=np.column_stack([np.ones(len(train)),train[FEATURES]])
    theta,*_=np.linalg.lstsq(A,train[TARGET],rcond=None)
    print("Multiple coefficients:",theta)
    results.to_csv(HERE/"validation_results.csv",index=False)
    pd.concat([p[["property_id"]].assign(partition=name) for p,name in [(train,"train"),(val,"validation"),(test,"test")]]).to_csv(HERE/"partitions.csv",index=False)
if __name__=="__main__":main()
