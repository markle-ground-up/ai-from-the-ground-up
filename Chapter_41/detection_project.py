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
    if not data or any(y not in (0,1) for _,y in data):  # input check added 1 January 2027
        raise ValueError("evaluate needs at least one (score, label) row with labels 0 or 1")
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
    further_checks(selected)
## @brief Specificity at a threshold (added 1 January 2027).
#  @param data  List of (score, label).
#  @param t     Threshold; alert when score >= t.
#  @return TN / (TN + FP), or 0 if there are no normal rows.
def specificity(data,t):
    x=evaluate(data,t);return x["TN"]/(x["TN"]+x["FP"]) if x["TN"]+x["FP"] else 0
## @brief Candidate thresholds: every distinct validation score (added 1 January 2027).
#  @param data  List of (score, label).
#  @return Sorted list of distinct scores.
def candidate_thresholds(data):
    return sorted({s for s,y in data})
## @brief Lowest-cost threshold among all distinct scores; ties go to the lower threshold.
#  @param data  Validation list of (score, label).
#  @return Selected threshold.
def select_threshold(data):
    return min(candidate_thresholds(data),key=lambda t:(evaluate(data,t)["cost"],t))
## @brief Precision if sensitivity and specificity stayed fixed at another prevalence.
#  precision = sens*p / (sens*p + (1-spec)*(1-p)).
#  @param sensitivity  True-positive rate, 0 to 1.
#  @param spec         True-negative rate, 0 to 1.
#  @param prevalence   Fraction of events, 0 to 1.
#  @return Precision at that prevalence.
#  @throws ValueError for inputs outside [0, 1] or if no alerts would occur.
def precision_at_prevalence(sensitivity,spec,prevalence):
    for name,value in (("sensitivity",sensitivity),("specificity",spec),("prevalence",prevalence)):
        if not 0<=value<=1: raise ValueError(name+" must be between 0 and 1")
    alerts=sensitivity*prevalence+(1-spec)*(1-prevalence)
    if alerts==0: raise ValueError("precision is undefined when there are no alerts")
    return sensitivity*prevalence/alerts
## @brief Further checks added 1 January 2027, after the book's worked example: the trivial
#  baselines on the same cost, a search over every validation score, and prevalence transfer.
#  @param selected  The threshold chosen by the book's three-candidate search.
def further_checks(selected):
    print("further checks (added after the book's worked example):")
    print("  note: the test-set figures below describe the methods after the choice was made;")
    print("  they must not be used to change the chosen threshold.")
    for name,t in (("alert-all",float("-inf")),("alert-none",float("inf"))):
        print(" ",name,"baseline cost: validation",evaluate(VALID,t)["cost"],"test",evaluate(TEST,t)["cost"])
    print("  every distinct validation score as a candidate (a threshold between two scores")
    print("  behaves like the next score up; alert-none is the baseline above):")
    for t in candidate_thresholds(VALID):
        x=evaluate(VALID,t);print("   validation",t,"FP",x["FP"],"FN",x["FN"],"cost",x["cost"])
    dense=select_threshold(VALID)
    print("  wider search selects",dense,"validation cost",evaluate(VALID,dense)["cost"],
          "test cost",evaluate(TEST,dense)["cost"],"| book selection",selected,
          "validation cost",evaluate(VALID,selected)["cost"],"test cost",evaluate(TEST,selected)["cost"])
    print("  with 8 validation rows the wider search fits the validation set more closely, but it",
          "does not do better on the test set: treat small-sample threshold choices as provisional")
    sens=evaluate(TEST,selected)["recall"];spec=specificity(TEST,selected)
    print(f"  prevalence transfer at threshold {selected}, holding test sensitivity {sens:.2f} and specificity {spec:.2f} fixed:")
    for prevalence in (0.40,0.05,0.01,0.001):
        print(f"    prevalence {prevalence:.3f} precision {precision_at_prevalence(sens,spec,prevalence):.4f}")
if __name__=="__main__":main()
