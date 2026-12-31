# SPDX-License-Identifier: MIT
## @file feature_project.py
# @brief AI from the Ground Up - Chapter 9.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 9: feature preparation on synthetic motor data."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler, OneHotEncoder
from sklearn.feature_selection import VarianceThreshold
HERE=Path(__file__).resolve().parent
NUMERIC=["load_percent","speed_rpm","vibration_mm_s","supply_rating_v","load_fraction"]
KEEP=["load_percent","speed_rpm","vibration_mm_s"]

## @brief Load the readings and add repeat index, speed and vibration features.
#  @return DataFrame with the engineered features.
def create_dataset():
    d=pd.read_csv(HERE/"motor_readings.csv")
    repeat=((d["reading_id"]-1)%16)//4
    d["repeat_index"]=repeat
    d["speed_rpm"]=1000+8*d["load_percent"]+repeat.map({0:-20,1:10,2:20,3:-10})
    d["vibration_mm_s"]=repeat.map({0:0.8,1:1.2,2:1.0,3:1.4})+d["motor_id"].map({"A":0,"B":.2,"C":.4})
    d["supply_rating_v"]=24
    d["load_fraction"]=d["load_percent"]/100
    return d

## @brief Show how scaling changes which candidate is nearest.
#  @return Tuple (raw distances, scaled distances, fitted scaler).
def distance_demo():
    reference=np.array([[30.,800.],[50.,1200.]])
    query=np.array([[40.,1000.]])
    candidates=np.array([[60.,1010.],[41.,1200.]])
    scaler=StandardScaler().fit(reference)
    raw=np.linalg.norm(candidates-query,axis=1)
    scaled=np.linalg.norm(scaler.transform(candidates)-scaler.transform(query),axis=1)
    return raw,scaled,scaler

## @brief Split by repeat, fit feature selection, scaling and encoding on the training rows, and transform both sets.
#  @param d  DataFrame from create_dataset().
#  @return Tuple (train, test, selector, scaler, encoder, transformed train, transformed test).
def prepare(d):
    # Hold out the fourth repeat at each motor/load combination.
    train=d.loc[d["repeat_index"]<3].copy()
    test=d.loc[d["repeat_index"]==3].copy()
    selector=VarianceThreshold(threshold=0).fit(train[NUMERIC])
    nonconstant=selector.get_feature_names_out().tolist()
    # Remove exact unit-conversion redundancy; keep the physical percentage.
    selected=[c for c in nonconstant if c!="load_fraction"]
    scaler=StandardScaler().fit(train[selected])
    encoder=OneHotEncoder(handle_unknown="ignore",sparse_output=False).fit(train[["motor_id"]])
    ## @brief Apply the fitted scaler and encoder to a DataFrame.
    #  @param frame  Rows to transform.
    #  @return DataFrame of scaled numeric and one-hot columns.
    def transform(frame):
        num=pd.DataFrame(scaler.transform(frame[selected]),columns=selected,index=frame.index)
        cat=pd.DataFrame(encoder.transform(frame[["motor_id"]]),
                         columns=encoder.get_feature_names_out(),index=frame.index)
        return pd.concat([num,cat],axis=1)
    return train,test,selector,scaler,encoder,transform(train),transform(test)

## @brief Run the Chapter 9 feature project, print each step's results and save the feature CSV files.
def main():
    d=create_dataset()
    train,test,selector,scaler,encoder,Xtrain,Xtest=prepare(d)
    print("Rows:",len(d),"Train:",len(train),"Test:",len(test))
    print("Training variance:\n",train[NUMERIC].var(ddof=0).round(6).to_string())
    print("Nonconstant:",selector.get_feature_names_out().tolist())
    print("Training correlation:\n",train[KEEP+["load_fraction","observed_temp_c"]].corr().round(4))
    print("Training scaler means:",scaler.mean_)
    print("Training scaler SD:",scaler.scale_)
    print("Output columns:",Xtrain.columns.tolist())
    print("Output shapes:",Xtrain.shape,Xtest.shape)
    print("Scaled training means:",Xtrain[KEEP].mean().round(8).tolist())
    print("Scaled training variance:",Xtrain[KEEP].var(ddof=0).round(8).tolist())
    raw,scaled,_=distance_demo()
    print("Raw distances B,C:",raw.round(4))
    print("Scaled distances B,C:",scaled.round(4))
    minmax=MinMaxScaler().fit([[25],[100]])
    print("MinMax 50,125:",minmax.transform([[50],[125]]).ravel())
    d.to_csv(HERE/"extended_motor_readings.csv",index=False)
    for x,part,name in [(Xtrain,train,"train_features.csv"),(Xtest,test,"test_features.csv")]:
        x.assign(reading_id=part["reading_id"],observed_temp_c=part["observed_temp_c"]).to_csv(HERE/name,index=False)

if __name__=="__main__":
    main()
