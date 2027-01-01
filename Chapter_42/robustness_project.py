# SPDX-License-Identifier: MIT
## @file robustness_project.py
# @brief AI from the Ground Up - Chapter 42.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Prespecified fictional environmental measurement shifts, not attack generation."""
CASES=[(18,0),(19,0),(20,0),(21,0),(23,1),(24,1),(25,1),(26,1)]
# In the fictional task the reference labels are retained across measurement conditions.
CONDITIONS={"reference":(0,0,0,0,0,0,0,0),
            "calibration_offset":(2,2,2,2,2,2,2,2),
            "mixed_noise":(1,-1,2,-2,1,-1,2,-2)}
## @brief Classify a reading, or return None if out of range or inside the review band.
#  @param reading  Reading value.
#  @param review   True to use the review band.
#  @return 0, 1 or None.
def classify(reading,review=False):
    if isinstance(reading,bool) or not isinstance(reading,(int,float)): return None  # input check added 1 January 2027
    if not 0<=reading<=40: return None
    if review and 21<=reading<=23:return None
    return int(reading>=22)
## @brief Evaluate one test condition.
#  @param name    Condition name.
#  @param review  True to use the review band.
#  @return Dict of correct, decided and total counts.
def evaluate(name,review=False):
    correct=decided=0
    for (value,y),delta in zip(CASES,CONDITIONS[name]):
        p=classify(value+delta,review)
        if p is not None:decided+=1;correct+=int(p==y)
    return {"correct":correct,"decided":decided,"total":len(CASES),
            "coverage":decided/len(CASES),"decided_accuracy":correct/decided if decided else None}
## @brief Print results for each condition with and without the review band.
def main():
    for name in CONDITIONS:
        print(name,"unrestricted",evaluate(name),"review band",evaluate(name,True))
if __name__=="__main__":main()
