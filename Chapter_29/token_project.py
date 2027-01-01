# SPDX-License-Identifier: MIT
## @file token_project.py
# @brief AI from the Ground Up - Chapter 29.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Original synthetic corpus: token IDs and co-occurrence context vectors."""
import re
import warnings
from collections import Counter
import numpy as np
CORPUS=["motor draws current","motor produces torque","pump draws current","pump produces flow",
        "bearing produces vibration","bearing increases friction","motor draws current","pump produces flow"]
## @brief Split text into lowercase word, number and punctuation tokens.
#  @param text  Input text.
#  @return List of tokens.
def tokenize(text):
    if any(ord(ch)>127 and ch.isalnum() for ch in text):  # added 1 January 2027: non-ASCII letters and digits are dropped
        warnings.warn("non-ASCII letters and digits are dropped by this ASCII-only tokenizer",stacklevel=2)
    return re.findall(r"[a-z]+|[0-9]+|[^\w\s]",text.lower())
## @brief Build a vocabulary with an unknown-word token.
#  @param sentences  Training sentences.
#  @return Dict of token to ID.
def vocab(sentences):
    return {w:i for i,w in enumerate(["<unk>"]+sorted(set(w for s in sentences for w in tokenize(s))))}
## @brief Convert text to token IDs.
#  @param text  Input text.
#  @param v     Vocabulary.
#  @return List of IDs.
def encode(text,v):
    return [v.get(w,v["<unk>"]) for w in tokenize(text)]
## @brief Count co-occurrences within a window.
#  @param sentences  Sentences.
#  @param v          Vocabulary.
#  @param window     Words on each side.
#  @return Co-occurrence count matrix.
def contexts(sentences,v,window=1):
    if isinstance(window,bool) or not isinstance(window,int) or window<1:  # input check added 1 January 2027
        raise ValueError("window must be a positive integer")
    C=np.zeros((len(v),len(v)),dtype=int)
    for s in sentences:
        ids=encode(s,v)
        for i,a in enumerate(ids):
            for j in range(max(0,i-window),min(len(ids),i+window+1)):
                if j!=i:C[a,ids[j]]+=1
    return C
## @brief Calculate cosine similarity.
#  @param a  First vector.
#  @param b  Second vector.
#  @return Similarity, or 0.0 if either vector is zero.
def cosine(a,b):
    d=np.linalg.norm(a)*np.linalg.norm(b)
    return float(a@b/d) if d else 0.0
## @brief Print the vocabulary, tokens, IDs and word similarities.
def main():
    v=vocab(CORPUS);C=contexts(CORPUS,v)
    print("vocabulary:",v);print("tokens:",tokenize("Motor draws current."));print("IDs:",encode("Motor draws current.",v))
    for w in ['motor','pump','bearing']:
        print(w,{t:int(C[v[w],i]) for t,i in v.items() if C[v[w],i]})
    for a,b in [('motor','pump'),('motor','bearing'),('pump','bearing')]:print(a,b,f"{cosine(C[v[a]],C[v[b]]):.6f}")
if __name__=="__main__": main()
