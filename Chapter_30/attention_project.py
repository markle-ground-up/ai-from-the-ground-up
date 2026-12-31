# SPDX-License-Identifier: MIT
## @file attention_project.py
# @brief AI from the Ground Up - Chapter 30.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Scaled dot-product attention with explicit row softmax."""
import numpy as np
X=np.array([[1.,0.],[0.,1.],[1.,1.]])
## @brief Calculate scaled dot-product attention.
#  @param Q       Query matrix.
#  @param K       Key matrix.
#  @param V       Value matrix.
#  @param causal  True to hide later positions.
#  @return Tuple (attention weights, outputs).
#  @throws ValueError if a causal mask is used with unaligned sequences.
def attention(Q,K,V,causal=False):
    scores=Q@K.T/np.sqrt(K.shape[1])
    if causal:
        if Q.shape[0]!=K.shape[0]:raise ValueError("Aligned sequences required")
        scores=np.where(np.triu(np.ones(scores.shape,dtype=bool),1),-np.inf,scores)
    e=np.exp(scores-scores.max(axis=1,keepdims=True));A=e/e.sum(axis=1,keepdims=True)
    return A,A@V
## @brief Print attention weights and outputs with and without a causal mask.
def main():
    np.set_printoptions(precision=4,suppress=True)
    for causal in (False,True):
        a,z=attention(X,X,X,causal);print("causal",causal,"weights\n",a,"\noutput\n",z)
if __name__=="__main__":main()
