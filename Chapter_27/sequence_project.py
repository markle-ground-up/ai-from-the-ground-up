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
#  @param seed    Seed for initialization (27 is the original configuration).
#  @param wscale  Standard deviation of the recurrent weights W (0.15 originally).
#  @return List [U, W, b, v, c].
def init(seed=27,wscale=.15):
    r=np.random.default_rng(seed);return [r.normal(0,.3,(1,8)),r.normal(0,wscale,(8,8)),np.zeros(8),r.normal(0,.3,8),np.zeros(1)]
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
#  @param seed    Seed for initialization and shuffling (27 is the original).
#  @param wscale  Standard deviation of the initial recurrent weights.
#  @return Trained parameters.
def train(epochs=100,lr=.015,seed=27,wscale=.15):
    X,y,tr,va,te,mu,std=data();r=np.random.default_rng(seed);p=init(seed,wscale);ids=np.flatnonzero(tr)
    for _ in range(epochs):
        order=r.permutation(ids)
        for j in range(0,len(order),64):
            q=order[j:j+64];_,g=loss_grads(X[q],y[q],p)
            norm=np.sqrt(sum(np.sum(a*a) for a in g));scale=min(1,5/max(norm,1e-12));p=[a-lr*scale*b for a,b in zip(p,g)]
    return p
## @brief Root mean squared error in original units.
#  @param pred  Predictions in standardized units.
#  @param y     Targets in standardized units.
#  @param std   Standard deviation used to standardize the series.
#  @return RMSE in original units.
def rmse(pred,y,std):
    return float(np.sqrt(np.mean((pred-y)**2))*std)
## @brief Training-loss, gradient-norm and recurrent spectral-radius diagnostics.
#  @param p  Network parameters.
#  @return Dict with train MSE (standardized units), full-training-set gradient
#          norm, and the spectral radius (largest eigenvalue magnitude) of W.
def diagnostics(p):
    X,y,tr,va,te,mu,std=data();loss,g=loss_grads(X[tr],y[tr],p)
    return {"train_mse":float(loss),
            "grad_norm":float(np.sqrt(sum(np.sum(a*a) for a in g))),
            "spectral_radius_W":float(max(abs(np.linalg.eigvals(p[1]))))}
## @brief Validation-RMSE sensitivity sweep around the original configuration.
#  @details Diagnostic only: the original configuration (seed 27, lr=0.015,
#           W init sd=0.15, 100 epochs) stays the headline result. The sweep is
#           scored on validation data only, never on the test set, and no
#           swept configuration is selected or substituted for the original.
#  @return List of (label, validation RMSE) pairs.
def sensitivity():
    X,y,tr,va,te,mu,std=data();rows=[]
    for lr in [.005,.05,.15]:
        rows.append((f"lr={lr:g}",rmse(forward(X[va],train(lr=lr))[1],y[va],std)))
    for wscale in [.35,.5]:
        rows.append((f"W init sd={wscale:g}",rmse(forward(X[va],train(wscale=wscale))[1],y[va],std)))
    for seed in [1,2,3]:
        rows.append((f"seed={seed}",rmse(forward(X[va],train(seed=seed))[1],y[va],std)))
    return rows
## @brief Compare the last-value baseline, a linear model and the recurrent network by RMSE, and save the test predictions.
def main():
    X,y,tr,va,te,mu,std=data();p=train();A=np.c_[np.ones(tr.sum()),X[tr]];w=np.linalg.lstsq(A,y[tr],rcond=None)[0]
    scores={}
    for name,m in [('validation',va),('test',te)]:
        bas=X[m,-1];lin=np.c_[np.ones(m.sum()),X[m]]@w;pred=forward(X[m],p)[1]
        scores[name]={tag:rmse(q,y[m],std) for tag,q in [('persistence',bas),('linear',lin),('RNN',pred)]}
        print(name,[(tag,scores[name][tag]) for tag in ('persistence','linear','RNN')])
    # The RNN is a negative result here; print the margins instead of hiding them.
    for name in ('validation','test'):
        s=scores[name]
        print(f"margin ({name}): RNN is {100*(s['RNN']/s['linear']-1):.1f}% worse than linear AR(12) "
              f"and {100*(1-s['RNN']/s['persistence']):.1f}% better than persistence")
    print("diagnostics at init:",diagnostics(init()))
    print("diagnostics after training (original config: seed=27, lr=0.015, W init sd=0.15, 100 epochs):",diagnostics(p))
    print("sensitivity (validation RMSE, diagnostic only; original config above is the headline):")
    for label,value in sensitivity():print(" ",label,round(value,5))
    np.savez(HERE/'sequence_results.npz',actual=y[te]*std+mu,pred=forward(X[te],p)[1]*std+mu,persistence=X[te,-1]*std+mu)
if __name__=='__main__':main()
