# SPDX-License-Identifier: MIT
## @file sequence_project.py
# @brief AI from the Ground Up - Chapter 27.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Time-ordered next-step forecasting; NumPy RNN through finite window BPTT."""
import numpy as np
from pathlib import Path
HERE=Path(__file__).resolve().parent
## @brief Generate the noisy signal and build standardized input windows and targets.
#  @return Tuple (X, y, train, validation and test masks, mean, standard deviation).
def data():
    rng=np.random.default_rng(27);t=np.arange(1200)
    s=np.sin(t*.09)+.35*np.sin(t*.023)+rng.normal(0,.08,len(t))
    mean=s[:720].mean();std=s[:720].std();z=(s-mean)/std
    ids=np.arange(12,len(z));X=np.stack([z[i-12:i] for i in ids]);y=z[ids]
    tr=ids<720;va=(ids>=720)&(ids<960);te=ids>=960
    return X,y,tr,va,te,mean,std
## @brief Create the initial recurrent network weights.
#  @return List [U, W, b, v, c].
def init():
    r=np.random.default_rng(27);return [r.normal(0,.3,(1,8)),r.normal(0,.15,(8,8)),np.zeros(8),r.normal(0,.3,8),np.zeros(1)]
## @brief Run the recurrent network over each window.
#  @param X  Input windows.
#  @param p  Network parameters.
#  @return Tuple (list of hidden states, predictions).
def forward(X,p):
    U,W,b,v,c=p;hs=[np.zeros((len(X),8))]
    for i in range(X.shape[1]):hs.append(np.tanh(X[:,i:i+1]@U+hs[-1]@W+b))
    return hs,hs[-1]@v+c[0]
## @brief Calculate the mean squared error and the gradients by backpropagation through time.
#  @param X  Input windows.
#  @param y  Targets.
#  @param p  Network parameters.
#  @return Tuple (loss, list of gradients).
def loss_grads(X,y,p):
    U,W,b,v,c=p;hs,pr=forward(X,p);d=2*(pr-y)/len(y)
    dv=hs[-1].T@d;dc=np.array([d.sum()]);dh=d[:,None]*v
    gu=np.zeros_like(U);gw=np.zeros_like(W);gb=np.zeros_like(b)
    for i in range(X.shape[1]-1,-1,-1):
        a=dh*(1-hs[i+1]**2);gu+=X[:,i:i+1].T@a;gw+=hs[i].T@a;gb+=a.sum(0);dh=a@W.T
    return np.mean((pr-y)**2),[gu,gw,gb,dv,dc]
## @brief Train the recurrent network with mini-batch gradient descent.
#  @param epochs  Number of passes.
#  @param lr      Learning rate.
#  @return Trained parameters.
def train(epochs=100,lr=.015):
    X,y,tr,va,te,mu,std=data();r=np.random.default_rng(27);p=init();ids=np.flatnonzero(tr)
    for _ in range(epochs):
        order=r.permutation(ids)
        for j in range(0,len(order),64):
            q=order[j:j+64];_,g=loss_grads(X[q],y[q],p)
            norm=np.sqrt(sum(np.sum(a*a) for a in g));scale=min(1,5/max(norm,1e-12));p=[a-lr*scale*b for a,b in zip(p,g)]
    return p
## @brief Compare the last-value baseline, a linear model and the recurrent network by RMSE, and save the test predictions.
def main():
    X,y,tr,va,te,mu,std=data();p=train();A=np.c_[np.ones(tr.sum()),X[tr]];w=np.linalg.lstsq(A,y[tr],rcond=None)[0]
    for name,m in [('validation',va),('test',te)]:
        bas=X[m,-1];lin=np.c_[np.ones(m.sum()),X[m]]@w;pred=forward(X[m],p)[1]
        print(name,[(tag,float(np.sqrt(np.mean((q-y[m])**2))*std)) for tag,q in [('persistence',bas),('linear',lin),('RNN',pred)]])
    np.savez(HERE/'sequence_results.npz',actual=y[te]*std+mu,pred=forward(X[te],p)[1]*std+mu,persistence=X[te,-1]*std+mu)
if __name__=='__main__':main()
