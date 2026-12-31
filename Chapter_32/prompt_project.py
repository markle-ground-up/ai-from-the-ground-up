# SPDX-License-Identifier: MIT
## @file prompt_project.py
# @brief AI from the Ground Up - Chapter 32.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Evaluate two authored output fixtures. No live model is called."""
import json
CASES=[
 {"id":"A","source":"Sample A: 21 C, limit 25 C.","expected":"within","baseline":"Looks fine.","structured":'{"status":"within","source":"A"}'},
 {"id":"B","source":"Sample B: 31 C, limit 25 C.","expected":"above","baseline":"Probably above limit.","structured":'{"status":"above","source":"B"}'},
 {"id":"C","source":"Sample C: temperature unavailable, limit 25 C.","expected":"unknown","baseline":'{"status":"within","source":"C"}',"structured":'{"status":"unknown","source":"C"}'},
 {"id":"D","source":"Sample D: 25 C, limit 25 C.","expected":"within","baseline":'{"status":"within","source":"E"}',"structured":'{"status":"within","source":"D"}'}]
## @brief Check one model response for valid JSON, the correct status and the correct source.
#  @param text  Response text.
#  @param case  Test case with expected values.
#  @return Tuple of three booleans (schema, status, source).
def score(text,case):
    try:d=json.loads(text)
    except (ValueError,TypeError):return (False,False,False)
    schema=isinstance(d,dict) and set(d)=={"status","source"} and d["status"] in ("within","above","unknown") and isinstance(d["source"],str)
    if not schema:return False,False,False
    return True,d["status"]==case["expected"],d["source"]==case["id"]
## @brief Score the baseline and structured responses and print the totals.
def main():
    for mode in ("baseline","structured"):
        outcomes=[score(c[mode],c) for c in CASES]
        print(mode,"schema",sum(x[0] for x in outcomes),"status",sum(x[1] for x in outcomes),"source",sum(x[2] for x in outcomes),"all",sum(all(x) for x in outcomes),"of",len(CASES))
if __name__=="__main__":main()
