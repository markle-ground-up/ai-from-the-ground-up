# SPDX-License-Identifier: MIT
## @file density_project.py
# @brief AI from the Ground Up - Chapter 20.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Compare compact-cluster methods and density connectivity on synthetic moons."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.datasets import make_moons
from sklearn.cluster import KMeans,AgglomerativeClustering,DBSCAN
from sklearn.metrics import adjusted_rand_score,silhouette_score
HERE=Path(__file__).resolve().parent
## @brief Generate the two-moons dataset.
#  @return Tuple (X, y).
def data():
    return make_moons(n_samples=300,noise=.045,random_state=20)
## @brief Compare k-means, Ward clustering and DBSCAN on the moons data.
#  @return Tuple (results DataFrame, data with cluster labels).
def compare():
    X,y=data()
    models={"K-means":KMeans(n_clusters=2,n_init=20,random_state=42),
        "Ward":AgglomerativeClustering(n_clusters=2,linkage="ward"),
        "Single":AgglomerativeClustering(n_clusters=2,linkage="single"),
        "Complete":AgglomerativeClustering(n_clusters=2,linkage="complete"),
        "DBSCAN 0.10":DBSCAN(eps=.10,min_samples=5),
        "DBSCAN 0.15":DBSCAN(eps=.15,min_samples=5),
        "DBSCAN 0.30":DBSCAN(eps=.30,min_samples=5)}
    rows=[];p=pd.DataFrame(dict(x=X[:,0],y=X[:,1],simulation_group=y))
    for name,m in models.items():
        labels=m.fit_predict(X); keep=labels!=-1; k=len(set(labels[keep]))
        # Silhouette on non-noise points only; report coverage separately.
        sil=silhouette_score(X[keep],labels[keep]) if 2<=k<keep.sum() else np.nan
        rows.append((name,k,int((~keep).sum()),keep.mean(),sil,adjusted_rand_score(y,labels)))
        p[name]=labels
    return pd.DataFrame(rows,columns=["model","clusters","noise","coverage","silhouette_nonnoise","ARI_all"]),p
## @brief Run the Chapter 20 density project, print the results and save the CSV files.
def main():
    r,p=compare();print(r.to_string(index=False));r.to_csv(HERE/"comparison.csv",index=False);p.to_csv(HERE/"synthetic_moons.csv",index=False)
if __name__=="__main__":main()
