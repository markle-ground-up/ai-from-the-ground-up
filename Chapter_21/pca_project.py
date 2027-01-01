# SPDX-License-Identifier: MIT
## @file pca_project.py
# @brief AI from the Ground Up - Chapter 21.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""PCA on digit pixels; fit on development data, reconstruct held-out images."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.decomposition import PCA
HERE=Path(__file__).resolve().parent
## @brief Load the digits dataset and split its indices 80/20 with stratification.
#  @return Tuple (X, y, train indices, test indices).
def split():
    X,y=load_digits(return_X_y=True)
    tr,te=train_test_split(np.arange(len(y)),test_size=.2,stratify=y,random_state=42)
    return X,y,tr,te
## @brief Calculate principal components from the covariance matrix.
#  @param X  Data matrix.
#  @return Tuple (mean, eigenvalues in descending order, eigenvectors as columns).
def manual(X):
    if len(X)<2: raise ValueError("at least two rows are needed to estimate a covariance")  # input check added 1 January 2027
    mean=X.mean(axis=0);Z=X-mean
    values,V=np.linalg.eigh(Z.T@Z/(len(Z)-1))
    return mean,values[::-1],V[:,::-1]
## @brief Compare PCA with 2 to 64 components by explained variance and test reconstruction error.
#  @return Tuple (results, test images, reconstructions, explained variance ratios).
def compare():
    X,y,tr,te=split(); rows=[];recon={}
    for k in [2,8,16,32,64]:
        m=PCA(n_components=k,svd_solver="full").fit(X[tr])
        Z=m.transform(X[te]);rec=m.inverse_transform(Z)
        rows.append((k,m.explained_variance_ratio_.sum(),np.mean((X[te]-rec)**2)))
        recon[k]=rec
    p=PCA(svd_solver="full").fit(X[tr])
    return pd.DataFrame(rows,columns=["components","train_variance_ratio","test_pixel_MSE"]),X[te],recon,p.explained_variance_ratio_
## @brief Run the Chapter 21 PCA project, print the results and save the CSV file.
def main():
    r,X,recon,v=compare()
    print(r.to_string(index=False))
    r.to_csv(HERE/"pca_comparison.csv",index=False)
    pd.DataFrame(dict(component=np.arange(1,65),ratio=v,cumulative=np.cumsum(v))).to_csv(HERE/"variance.csv",index=False)
    np.savez_compressed(HERE/"reconstructions.npz",original=X,**{f"k{k}":a for k,a in recon.items()})
if __name__=="__main__":main()
