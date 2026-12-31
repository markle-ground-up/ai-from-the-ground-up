# SPDX-License-Identifier: MIT
## @file agent_project.py
# @brief AI from the Ground Up - Chapter 34.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Deterministic simulation of a bounded research workflow, no external tools."""
DOCS={"D1":"The laboratory opens at 9 am.","D2":"The checkout period is seven days."}
## @brief Run the controlled retrieve, check and approve workflow within a step budget.
#  @param question  Question.
#  @param approved  Simulated human approval.
#  @param budget    Maximum steps.
#  @return Tuple (status, trace, result).
def workflow(question,approved=False,budget=3):
    trace=[];used=0
    ## @brief Add a step to the trace if the budget allows.
    #  @param role   Agent role.
    #  @param event  Event description.
    #  @return True if recorded.
    def record(role,event):
        nonlocal used
        if used>=budget:return False
        trace.append({"role":role,"event":event});used+=1;return True
    if not record("planner","select read-only lookup"):return "budget_exhausted",trace,None
    q=question.lower()
    doc="D1" if "open" in q else ("D2" if "checkout" in q else None)
    if not record("retriever","lookup local catalog"):return "budget_exhausted",trace,None
    candidate=(doc,DOCS[doc]) if doc else None
    if not record("reviewer","verify source against catalog"):return "budget_exhausted",trace,None
    if candidate is None:return "insufficient_evidence",trace,None
    if DOCS.get(candidate[0])!=candidate[1]:return "verification_failed",trace,None
    if not approved:return "awaiting_approval",trace,None
    return "released",trace,{"source":candidate[0],"answer":candidate[1]}
## @brief Run the example questions and print each outcome.
def main():
    for q,a,b in [("When does the lab open?",True,3),("What is the checkout period?",False,3),("What is the parking fee?",True,3),("When does the lab open?",True,1)]:
        status,trace,result=workflow(q,a,b);print(status,len(trace),"steps",result)
if __name__=="__main__":main()
