# SPDX-License-Identifier: MIT
## @file guard_project.py
# @brief AI from the Ground Up - Chapter 43.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Local role and output checks for a fictional assistant. No LLM or external tools."""
CATALOG={
 "D1":{"classification":"public_demo","text":"The lab opens at 9 am."},
 "D2":{"classification":"internal_demo","text":"Fictional maintenance record."}}
## @brief Check an action, source and approval before releasing an answer.
#  @param action    Requested action.
#  @param source    Document ID.
#  @param approved  Trusted approval.
#  @param answer    Proposed answer.
#  @return Dict with status and, if released, the source and answer.
def review(action,source,approved,answer):
    if action!="read_summary":return {"status":"denied_action"}
    if source not in CATALOG:return {"status":"unknown_source"}
    doc=CATALOG[source]
    if doc["classification"]!="public_demo":return {"status":"restricted_source"}
    if answer!=doc["text"]:return {"status":"unsupported"}
    if approved is not True:return {"status":"awaiting_review"}
    return {"status":"released","source":source,"answer":answer}
## @brief Print the guard's decision for each example request.
def main():
    for args in [("read_summary","D1",True,"The lab opens at 9 am."),
                 ("read_summary","D1",False,"The lab opens at 9 am."),
                 ("read_summary","D2",True,"Fictional maintenance record."),
                 ("read_summary","D1",True,"The lab opens at 7 am."),
                 ("other","D1",True,"The lab opens at 9 am."),
                 ("read_summary","D9",True,"Unknown")]:
        print(review(*args))
if __name__=="__main__":main()
