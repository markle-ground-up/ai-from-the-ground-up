# SPDX-License-Identifier: MIT
## @file kmeans_project.py
# @brief AI from the Ground Up - Chapter 19.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Cluster original synthetic measurements; labels used only for simulation check."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score, adjusted_rand_score
HERE=Path(__file__).resolve().parent

## @brief Generate 300 points in three groups with very different feature scales.
#  @return Tuple (X, true group labels).
def data():
    X,y=make_blobs(n_samples=300,centers=[[-2,-1],[0,2],[3,-1]],cluster_std=.45,random_state=19)
    X=X*np.array([1,100])+[10,1000]
    return X,y

## @brief Perform one k-means update: assign points to the nearest center, then move each center to its points' mean.
#  @param X        Data matrix.
#  @param centers  Current centers.
#  @return Tuple (labels, new centers).
def lloyd_step(X,centers):
    X,centers=np.asarray(X,dtype=float),np.asarray(centers,dtype=float)
    if X.ndim!=2 or centers.ndim!=2 or X.shape[1]!=centers.shape[1] or len(centers)==0 \
            or not (np.isfinite(X).all() and np.isfinite(centers).all()):  # input check added 1 January 2027
        raise ValueError("finite 2-D X and centers with the same number of columns required")
    d=((X[:,None,:]-centers[None,:,:])**2).sum(axis=2)
    labels=d.argmin(axis=1)
    new=np.array([X[labels==j].mean(axis=0) if np.any(labels==j) else old
                  for j,old in enumerate(centers)])
    return labels,new

## @brief Compare k = 2 to 6 on standardized data and measure agreement with the true groups.
#  @return Tuple (results, selected k, standardized ARI, raw-scale ARI, data with cluster labels).
def compare():
    X,y=data();Z=StandardScaler().fit_transform(X)
    rows=[]
    for k in range(2,7):
        m=KMeans(n_clusters=k,n_init=20,random_state=42).fit(Z)
        rows.append((k,m.inertia_,silhouette_score(Z,m.labels_)))
    r=pd.DataFrame(rows,columns=["k","inertia","silhouette"])
    k=int(r.loc[r.silhouette.idxmax(),"k"])
    m=KMeans(n_clusters=k,n_init=20,random_state=42).fit(Z)
    raw=KMeans(n_clusters=k,n_init=20,random_state=42).fit(X)
    return r,k,adjusted_rand_score(y,m.labels_),adjusted_rand_score(y,raw.labels_),pd.DataFrame(dict(width=X[:,0],resistance=X[:,1],cluster=m.labels_,simulation_group=y))
## @brief Run the Chapter 19 k-means project, print the results and save the CSV files.
def main():
    r,k,ari,raw,p=compare()
    print(r.to_string(index=False)); print("Selected k, standardized ARI, raw ARI:",k,ari,raw)
    r.to_csv(HERE/"cluster_comparison.csv",index=False);p.to_csv(HERE/"synthetic_measurements.csv",index=False)
if __name__=="__main__":main()
