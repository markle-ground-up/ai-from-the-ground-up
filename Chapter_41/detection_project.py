# SPDX-License-Identifier: MIT
## @file detection_project.py
# @brief AI from the Ground Up - Chapter 41.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Invented scalar review scores and reviewer labels; not real network traffic."""
from statistics import mean
TRAIN=[(1,0),(2,0),(3,0),(4,0),(5,1),(6,1),(7,1),(8,1)]
VALID=[(2,0),(4,0),(5,0),(6,0),(3,1),(4,1),(6,1),(8,1)]
TEST=[(1,0),(2,0),(3,0),(4,0),(5,0),(7,0),(2,1),(4,1),(5,1),(8,1)]
## @brief Set the threshold midway between the two class means.
#  @param data  List of (score, label).
#  @return Threshold.
#  @throws ValueError if the normal mean is not below the event mean.
def fit(data):
    m0=mean(s for s,y in data if y==0)
    m1=mean(s for s,y in data if y==1)
    if m0>=m1: raise ValueError("demo assumes ordered class means")
    return (m0+m1)/2
## @brief Calculate counts, precision, recall and cost at a threshold.
#  @param data  List of (score, label).
#  @param t     Threshold.
#  @return Dict of results.
def evaluate(data,t):
    tp=tn=fp=fn=0
    for s,y in data:
        p=int(s>=t)
        if y==1 and p==1:tp+=1
        elif y==0 and p==0:tn+=1
        elif y==0 and p==1:fp+=1
        else:fn+=1
    precision=tp/(tp+fp) if tp+fp else 0
    recall=tp/(tp+fn) if tp+fn else 0
    f1=2*precision*recall/(precision+recall) if precision+recall else 0
    return dict(TP=tp,TN=tn,FP=fp,FN=fn,precision=precision,recall=recall,
                f1=f1,accuracy=(tp+tn)/len(data),cost=fp+3*fn)
## @brief Choose the lowest-cost threshold on validation data, test it once and print the no-alert baseline.
def main():
    base=fit(TRAIN);candidates=[base-1,base,base+1]
    for t in candidates:
        x=evaluate(VALID,t);print("validation",t,"FP",x["FP"],"FN",x["FN"],"cost",x["cost"])
    selected=min(candidates,key=lambda t:(evaluate(VALID,t)["cost"],t))
    print("selected",selected)
    print("test",evaluate(TEST,selected))
    print("no-alert baseline accuracy",evaluate(TEST,float("inf"))["accuracy"])
if __name__=="__main__":main()
