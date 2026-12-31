# SPDX-License-Identifier: MIT
## @file security_project.py
# @brief AI from the Ground Up - Chapter 48.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Fictional data-governance acceptance cases; no real network or systems."""
POLICY={"viewer":{"summary"},"maintainer":{"summary","diagnostic"}}
RECORD={"device":"DEMO-01","sample_count":4,"fault_code":"DEMO","private_note":"fictional"}
CASES=[("viewer","summary",True),("viewer","diagnostic",False),("maintainer","diagnostic",True),
       ("unknown","summary",False),("maintainer","unknown",False)]
## @brief Return the data a role may see, or None if denied.
#  @param role    Role.
#  @param action  Action.
#  @return Minimized record or None.
def request(role,action):
    if action not in POLICY.get(role,set()):return None
    out={k:RECORD[k] for k in ("device","sample_count")}
    if action=="diagnostic":out["fault_code"]=RECORD["fault_code"]
    return out
## @brief Check every case against the expected decision and print the total.
def main():
    correct=0
    for role,action,expected in CASES:
        out=request(role,action);ok=(out is not None)==expected
        correct+=ok;print(role,action,"allowed" if out is not None else "denied","PASS" if ok else "FAIL")
    print("policy cases",correct,"/",len(CASES))
    print("private field disclosed",any("private_note" in (request(r,a) or {}) for r,a,_ in CASES))
if __name__=="__main__":main()
