# SPDX-License-Identifier: MIT
## @file planning_project.py
# @brief AI from the Ground Up - Chapter 44.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Example acceptance checklist: recorded evidence, not automatic project grading."""
CRITERIA={"reproducible_run":"Required run completed",
          "reserved_test":"Final evaluation performed on reserved cases",
          "limitations":"Limitations documented"}
DEMO={"reproducible_run":"pass","reserved_test":"pending","limitations":"pass"}
## @brief Record the status of each acceptance criterion.
#  @param criteria  Criteria.
#  @param evidence  Dict of criterion to status.
#  @return Dict of criterion to status (pending if no evidence).
def review(criteria,evidence):
    result={}
    for key in criteria:
        status=evidence.get(key,"pending")
        # "blocked" (the worksheet's example) and "waived" added 1 January 2027; only "pass" counts as passed.
        if status not in ("pass","fail","pending","blocked","waived"):raise ValueError("invalid status")
        result[key]=status
    return result
## @brief Print the status of each criterion and the number met.
def main():
    r=review(CRITERIA,DEMO)
    for k,v in r.items():print(k,v)
    print("met",sum(v=="pass" for v in r.values()),"of",len(r))
    print("ready for review",all(v=="pass" for v in r.values()))
if __name__=="__main__":main()
