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
## @brief Calculate counts, precision, recall, specificity and cost at a threshold.
#  Precision/recall/specificity are 0 when their denominator is 0 (the
#  alert-none policy therefore has precision 0 by convention).
#  @param data  List of (score, label).
#  @param t     Threshold; alert when score >= t.
#  @return Dict of results. Cost is FP + 3*FN.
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
    specificity=tn/(tn+fp) if tn+fp else 0
    f1=2*precision*recall/(precision+recall) if precision+recall else 0
    return dict(TP=tp,TN=tn,FP=fp,FN=fn,precision=precision,recall=recall,
                specificity=specificity,f1=f1,accuracy=(tp+tn)/len(data),
                alert_rate=(tp+fp)/len(data),cost=fp+3*fn)
## @brief Candidate thresholds: every distinct score observed in the data.
#  Searching only a few values around a guessed centre can miss the
#  lowest-cost threshold entirely, so sweep the observed scores instead.
#  @param data  List of (score, label).
#  @return Sorted list of distinct scores.
def candidate_thresholds(data):
    return sorted({s for s,y in data})
## @brief Choose the lowest-cost candidate threshold on validation data.
#  Ties go to the lower threshold, which alerts more and so favours recall.
#  @param data  Validation list of (score, label).
#  @return Selected threshold.
def select_threshold(data):
    return min(candidate_thresholds(data),key=lambda t:(evaluate(data,t)["cost"],t))
## @brief Precision if sensitivity/specificity stayed fixed at a new prevalence.
#  precision = sens*p / (sens*p + (1-spec)*(1-p)). This bridges the main
#  experiment (40-50% events) to the rare-event extension: the same detector
#  produces mostly false alerts when events are uncommon.
#  @param sensitivity  True-positive rate, 0 to 1.
#  @param specificity  True-negative rate, 0 to 1.
#  @param prevalence   Fraction of events, 0 to 1.
#  @return Precision at that prevalence.
#  @throws ValueError for inputs outside [0, 1] or if no alerts would occur.
def precision_at_prevalence(sensitivity,specificity,prevalence):
    for name,value in (("sensitivity",sensitivity),("specificity",specificity),
                       ("prevalence",prevalence)):
        if not 0<=value<=1: raise ValueError(name+" must be between 0 and 1")
    alerts=sensitivity*prevalence+(1-specificity)*(1-prevalence)
    if alerts==0: raise ValueError("precision is undefined when there are no alerts")
    return sensitivity*prevalence/alerts
## @brief Sweep thresholds on validation data, test the winner once, and
#  report the trivial alert-all / alert-none baselines beside it on cost.
def main():
    print("training midpoint",fit(TRAIN),"(for comparison; candidates come from validation scores)")
    for t in candidate_thresholds(VALID):
        x=evaluate(VALID,t);print("validation",t,"FP",x["FP"],"FN",x["FN"],"cost",x["cost"])
    selected=select_threshold(VALID)
    print("selected",selected,"validation cost",evaluate(VALID,selected)["cost"])
    for name,t in (("alert-all",float("-inf")),("alert-none",float("inf"))):
        print("validation",name,"baseline cost",evaluate(VALID,t)["cost"])
    test=evaluate(TEST,selected);print("test",test)
    for name,t in (("alert-all",float("-inf")),("alert-none",float("inf"))):
        print("test",name,"baseline",evaluate(TEST,t))
    print("prevalence transfer, holding test sensitivity",round(test["recall"],3),
          "and specificity",round(test["specificity"],3),"fixed:")
    for prevalence in (0.40,0.05,0.01,0.001):
        prec=precision_at_prevalence(test["recall"],test["specificity"],prevalence)
        print(f"  prevalence {prevalence:.3f} precision {prec:.4f}")
    print("At 1% prevalence only about 1 alert in 89 would be a true event;")
    print("compare the extension, where a better detector still collapses.")
if __name__=="__main__":main()
