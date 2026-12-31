# SPDX-License-Identifier: MIT
## @file framework_project.py
# @brief AI from the Ground Up - Chapter 25.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Matched full-batch SGD for NumPy, PyTorch and TensorFlow; optional imports."""
from pathlib import Path
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from time import perf_counter
HERE=Path(__file__).resolve().parent
## @brief Load the digits dataset, scale it and split its indices 60/20/20.
#  @return Tuple (X, y, train, validation and test indices).
def data():
    X,y=load_digits(return_X_y=True);X=X.astype(np.float64)/16
    dev,test=train_test_split(np.arange(len(y)),test_size=.2,stratify=y,random_state=42)
    tr,val=train_test_split(dev,test_size=.25,stratify=y[dev],random_state=42)
    return X,y,tr,val,test
## @brief Create the initial weights of the 64-32-10 network.
#  @return List [a, b, w, c].
def init():
    r=np.random.default_rng(25);return [r.normal(0,np.sqrt(2/64),(64,32)),np.zeros(32),r.normal(0,np.sqrt(2/32),(32,10)),np.zeros(10)]
## @brief Run the forward pass.
#  @param X  Input rows.
#  @param p  Network parameters.
#  @return Tuple (hidden activations, output scores).
def forward(X,p):
    a,b,w,c=p;h=np.maximum(X@a+b,0);return h,h@w+c
## @brief Calculate cross-entropy loss and accuracy.
#  @param X  Input rows.
#  @param y  Labels.
#  @param p  Network parameters.
#  @return Tuple (loss, accuracy).
def evaluate(X,y,p):
    _,z=forward(X,p);m=z.max(1);loss=np.mean(m+np.log(np.exp(z-m[:,None]).sum(1))-z[np.arange(len(y)),y]);return loss,np.mean(z.argmax(1)==y)
## @brief Train the network with NumPy gradients.
#  @param steps  Number of updates.
#  @param lr     Learning rate.
#  @return Tuple (parameters, training time in seconds).
def train_numpy(steps=300,lr=.25):
    X,y,tr,va,te=data();p=init();start=perf_counter()
    for _ in range(steps):
        h,z=forward(X[tr],p);q=np.exp(z-z.max(1,keepdims=True));q/=q.sum(1,keepdims=True);q[np.arange(len(tr)),y[tr]]-=1;q/=len(tr)
        dh=(q@p[2].T)*(h>0);gs=[X[tr].T@dh,dh.sum(0),h.T@q,q.sum(0)]
        p=[a-lr*g for a,g in zip(p,gs)]
    return p,perf_counter()-start
## @brief Train the same network with PyTorch.
#  @param steps  Number of updates.
#  @param lr     Learning rate.
#  @return Tuple (parameters, training time in seconds).
def train_torch(steps=300,lr=.25):
    import torch
    torch.set_num_threads(1);X,y,tr,va,te=data()
    a,b,w,c=[torch.tensor(v,dtype=torch.float64,requires_grad=True) for v in init()]
    opt=torch.optim.SGD([a,b,w,c],lr=lr);x=torch.tensor(X[tr]);target=torch.tensor(y[tr],dtype=torch.long)
    start=perf_counter()
    for _ in range(steps):
        opt.zero_grad();z=torch.relu(x@a+b)@w+c
        loss=torch.nn.functional.cross_entropy(z,target);loss.backward();opt.step()
    return [v.detach().numpy() for v in (a,b,w,c)],perf_counter()-start
## @brief Train the same network with TensorFlow.
#  @param steps  Number of updates.
#  @param lr     Learning rate.
#  @return Tuple (parameters, training time in seconds).
def train_tf(steps=300,lr=.25):
    import tensorflow as tf
    X,y,tr,va,te=data();a,b,w,c=[tf.Variable(v,dtype=tf.float64) for v in init()]
    opt=tf.keras.optimizers.SGD(learning_rate=lr);x=tf.constant(X[tr]);target=tf.constant(y[tr])
    start=perf_counter()
    for _ in range(steps):
        with tf.GradientTape() as tape:
            z=tf.nn.relu(x@a+b)@w+c
            loss=tf.reduce_mean(tf.nn.sparse_softmax_cross_entropy_with_logits(labels=target,logits=z))
        ps=[a,b,w,c];opt.apply_gradients(zip(tape.gradient(loss,ps),ps))
    return [v.numpy() for v in (a,b,w,c)],perf_counter()-start
## @brief Train with one framework and print the time and results.
#  @param which  "numpy", "torch" or "tensorflow".
#  @return Trained parameters.
def run(which='numpy'):
    X,y,tr,va,te=data();p,elapsed={'numpy':train_numpy,'torch':train_torch,'tensorflow':train_tf}[which]()
    print(which,'training time seconds',elapsed)
    for name,ids in [('train',tr),('validation',va),('test',te)]:print(name,evaluate(X[ids],y[ids],p))
    return p
if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser();a.add_argument('--backend',choices=['numpy','torch','tensorflow'],default='numpy');run(a.parse_args().backend)
