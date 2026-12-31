# SPDX-License-Identifier: MIT
## @file cnn_project.py
# @brief AI from the Ground Up - Chapter 26.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Train a small one-channel convolutional network in NumPy."""
from pathlib import Path
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
HERE=Path(__file__).resolve().parent
## @brief Extract every 3x3 patch from each image.
#  @param X  Images of shape (n, 8, 8).
#  @return Array of shape (n, 36, 9).
def patches(X):
    return sliding_window_view(X,(3,3),axis=(1,2)).reshape(len(X),36,9)
## @brief Load the digits dataset as patches and split its indices 60/20/20.
#  @return Tuple (patches, y, train, validation and test indices).
def data():
    d=load_digits();X=d.images/16;y=d.target
    dev,te=train_test_split(np.arange(len(y)),test_size=.2,stratify=y,random_state=42)
    tr,va=train_test_split(dev,test_size=.25,stratify=y[dev],random_state=42)
    return patches(X),y,tr,va,te
## @brief Create the initial convolution and output weights.
#  @return List [K, b, W, c].
def init():
    r=np.random.default_rng(26);return [r.normal(0,.3,(9,8)),np.zeros(8),r.normal(0,.1,(288,10)),np.zeros(10)]
## @brief Run the convolution, ReLU and output layers.
#  @param A  Patch array.
#  @param p  Network parameters.
#  @return Tuple (convolution outputs, hidden features, output scores).
def forward(A,p):
    K,b,W,c=p;u=A@K+b;h=np.maximum(u,0).reshape(len(A),288);return u,h,h@W+c
## @brief Calculate the cross-entropy loss and the gradients.
#  @param A  Patch array.
#  @param y  Labels.
#  @param p  Network parameters.
#  @return Tuple (loss, list of gradients).
def loss_grad(A,y,p):
    u,h,z=forward(A,p);m=z.max(1);ex=np.exp(z-m[:,None]);q=ex/ex.sum(1,keepdims=True)
    loss=np.mean(m+np.log(ex.sum(1))-z[np.arange(len(A)),y])
    q[np.arange(len(A)),y]-=1;q/=len(A)
    du=(q@p[2].T).reshape(u.shape)*(u>0)
    return loss,[A.reshape(-1,9).T@du.reshape(-1,8),du.sum((0,1)),h.T@q,q.sum(0)]
## @brief Train the network with mini-batch gradient descent.
#  @param epochs  Number of passes.
#  @param lr      Learning rate.
#  @return Trained parameters.
def train(epochs=40,lr=.12):
    A,y,tr,va,te=data();r=np.random.default_rng(26);p=init()
    for _ in range(epochs):
        order=r.permutation(tr)
        for st in range(0,len(order),64):
            ids=order[st:st+64];_,g=loss_grad(A[ids],y[ids],p);p=[a-lr*b for a,b in zip(p,g)]
    return p
## @brief Train the network and print the accuracy on each split.
def main():
    A,y,tr,va,te=data();p=train()
    for name,ids in [('train',tr),('validation',va),('test',te)]:
        print(name,np.mean(forward(A[ids],p)[2].argmax(1)==y[ids]))
    print('parameters',sum(a.size for a in p))
    np.savez(HERE/'trained_weights.npz',*p)
if __name__=='__main__':main()
