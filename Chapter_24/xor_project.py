# SPDX-License-Identifier: MIT
## @file xor_project.py
# @brief AI from the Ground Up - Chapter 24.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Two-layer neural network; full-batch gradient descent, no deep learning library."""
import numpy as np
import pandas as pd
from pathlib import Path
HERE=Path(__file__).resolve().parent
X=np.array([[0,0],[0,1],[1,0],[1,1]],float);Y=np.array([[0],[1],[1],[0]],float)
## @brief Create the initial weights of the 2-4-1 network.
#  @return List [W, b, V, c].
def init():
    r=np.random.default_rng(24)
    return r.normal(0,.8,(2,4)),np.zeros((1,4)),r.normal(0,.8,(4,1)),np.zeros((1,1))
## @brief Run the forward pass on the four XOR inputs.
#  @param p  Network parameters [W, b, V, c].
#  @return Tuple (hidden activations, output scores, output probabilities).
def forward(p):
    W,b,V,c=p;h=np.tanh(X@W+b);z=h@V+c;q=np.exp(-np.logaddexp(0,-z))
    return h,z,q
## @brief Calculate the mean cross-entropy loss.
#  @param p  Network parameters.
#  @return Loss value.
def loss(p):
    _,z,_=forward(p);return np.mean(np.logaddexp(0,z)-Y*z)
## @brief Calculate the gradients by backpropagation.
#  @param p  Network parameters.
#  @return Gradients in the same order as the parameters.
def grads(p):
    W,b,V,c=p;h,z,q=forward(p);d=(q-Y)/len(X);dh=(d@V.T)*(1-h*h)
    return X.T@dh,dh.sum(axis=0,keepdims=True),h.T@d,d.sum(axis=0,keepdims=True)
## @brief Train the network by gradient descent, recording the loss every 100 steps.
#  @param steps  Number of updates.
#  @param lr     Learning rate.
#  @return Tuple (trained parameters, loss history DataFrame).
def train(steps=3000,lr=.2):
    if isinstance(steps,bool) or not isinstance(steps,int) or steps<0 or not lr>0:  # input check added 1 January 2027
        raise ValueError("steps must be a non-negative integer and lr positive")
    p=init();records=[]
    for i in range(steps+1):
        if i%100==0 or i==steps:records.append((i,loss(p)))
        if i<steps:p=tuple(a-lr*g for a,g in zip(p,grads(p)))
    return p,pd.DataFrame(records,columns=['step','loss'])
## @brief Train the XOR network, print the loss and outputs, and save the loss history.
def main():
    p,r=train();print(r.iloc[[0,-1]].to_string(index=False));print(forward(p)[2].ravel())
    r.to_csv(HERE/'loss_history.csv',index=False)
if __name__=='__main__':main()
