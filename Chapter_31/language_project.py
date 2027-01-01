# SPDX-License-Identifier: MIT
## @file language_project.py
# @brief AI from the Ground Up - Chapter 31.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""A smoothed bigram language model trained on original toy sentences."""
import numpy as np
TRAIN=["sensor reads temperature","sensor reads pressure","sensor reads temperature",
       "motor produces torque","motor produces torque","pump produces flow","pump produces flow",
       "pump reads pressure","sensor reads pressure","motor produces torque"]
# Held-out test sentences: none appears in TRAIN. The first two recombine known
# words in unseen orders; the third adds the unseen word "voltage" (<unk>).
TEST=["sensor produces flow","pump reads temperature","motor reads voltage"]
V=["<bos>","<eos>","<unk>"]+sorted(set(w for s in TRAIN for w in s.split()))
I={w:i for i,w in enumerate(V)}
TARGET=[i for i,w in enumerate(V) if w!="<bos>"]
## @brief Yield consecutive token ID pairs, adding start and end tokens.
#  @param sentences  Sentences.
#  @return Generator of (previous ID, next ID).
def pairs(sentences):
    for s in sentences:
        ids=[I["<bos>"]]+[I.get(w,I["<unk>"]) for w in s.split()]+[I["<eos>"]]
        yield from zip(ids,ids[1:])
## @brief Fit smoothed bigram and unigram models.
#  @param sentences  Training sentences.
#  @param alpha      Additive smoothing.
#  @return Tuple (bigram matrix, unigram probabilities).
def fit(sentences,alpha=0.5):
    C=np.zeros((len(V),len(V)))
    for a,b in pairs(sentences): C[a,b]+=1
    P=C.copy();P[:,TARGET]+=alpha;P/=P.sum(1,keepdims=True)
    u=C.sum(0);u[TARGET]+=alpha;u/=u.sum()
    return P,u
## @brief Calculate the mean negative log-likelihood.
#  @param sentences  Test sentences.
#  @param P          Bigram matrix or unigram vector.
#  @return Mean negative log-likelihood.
def nll(sentences,P):
    return -float(np.mean([np.log(P[a,b]) if P.ndim==2 else np.log(P[b]) for a,b in pairs(sentences)]))
## @brief Sample a sentence from the bigram model.
#  @param P           Bigram matrix.
#  @param seed        Random seed.
#  @param max_tokens  Maximum length.
#  @return Generated text.
def generate(P,seed=4,max_tokens=10):
    rng=np.random.default_rng(seed);cur=I["<bos>"];out=[]
    for _ in range(max_tokens):
        cur=int(rng.choice(len(V),p=P[cur]))
        if cur==I["<eos>"]:break
        out.append(V[cur])
    return " ".join(out)
## @brief Compare the models in-sample and on held-out sentences; print a sample.
def main():
    P,u=fit(TRAIN)
    print(f"training sentences {len(TRAIN)}; held-out test sentences {len(TEST)}"
          " (no test sentence appears in training)")
    # In-sample scores flatter the model: it was fitted on those sentences.
    # Only the held-out scores estimate performance on unseen text.
    for label,sentences in [("training (in-sample)",TRAIN),("held-out test",TEST)]:
        for name,v in [("unigram",u),("bigram",P)]:
            a=nll(sentences,v)
            print(name,label,"NLL",round(a,6),"perplexity",round(np.exp(a),6))
    print("generated:",generate(P))
    print("training transitions",sum(1 for _ in pairs(TRAIN)),"test transitions",sum(1 for _ in pairs(TEST)))
if __name__=="__main__":main()
