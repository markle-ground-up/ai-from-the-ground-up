# SPDX-License-Identifier: MIT
## @file neuron_project.py
# @brief AI from the Ground Up - Chapter 23.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import numpy as np
from pathlib import Path
HERE=Path(__file__).resolve().parent
X=np.array([[0,0],[0,1],[1,0],[1,1]],float)
## @brief Calculate the logistic sigmoid without overflow.
#  @param z  Scalar or array.
#  @return Values between 0 and 1.
def sigmoid(z):return np.exp(-np.logaddexp(0,-np.asarray(z)))
## @brief Calculate softmax probabilities along the last axis.
#  @param z  Array of scores.
#  @return Probabilities that sum to 1.
def softmax(z):
    z=np.asarray(z,dtype=float)
    if z.size==0 or not np.isfinite(z).all():  # input check added 1 January 2027
        raise ValueError("softmax needs a non-empty array of finite scores")
    e=np.exp(z-z.max(axis=-1,keepdims=True));return e/e.sum(axis=-1,keepdims=True)
## @brief Train a perceptron on the four two-input logic cases.
#  @param y       Target outputs for inputs 00, 01, 10 and 11.
#  @param epochs  Number of passes.
#  @param eta     Learning rate.
#  @return Tuple (weights, bias, errors per epoch).
def perceptron(y,epochs=20,eta=1.):
    if len(y)!=len(X) or any(t not in (0,1) for t in y):  # input check added 1 January 2027
        raise ValueError(f"need {len(X)} labels, each 0 or 1")
    if epochs<0 or not eta>0: raise ValueError("epochs must be >= 0 and eta > 0")
    w=np.zeros(2);b=0.;history=[]
    for _ in range(epochs):
        errors=0
        for x,t in zip(X,y):
            p=int(w@x+b>=0);e=t-p
            w+=eta*e*x;b+=eta*e;errors+=int(e!=0)
        history.append(errors)
    return w,b,history
## @brief Train perceptrons for AND, OR and XOR and print the results.
def main():
    for name,y in [('AND',[0,0,0,1]),('OR',[0,1,1,1]),('XOR',[0,1,1,0])]:
        w,b,h=perceptron(y)
        print(name,w,b,(X@w+b>=0).astype(int),h)
    print('softmax:',softmax([2,1,0]))
if __name__=='__main__':main()
