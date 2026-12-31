# SPDX-License-Identifier: MIT
## @file privacy_project.py
# @brief AI from the Ground Up - Chapter 39.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Fictional local record policy. No real personal information or network."""
ALLOWED={"reader":{"summary"},"maintainer":{"summary","diagnostic"}}
## @brief Keep only the fields needed for a summary.
#  @param record  Full record.
#  @return Reduced record.
def minimize(record):
    return {k:record[k] for k in ("device","temperature_c","sample_count")}
## @brief Allow or deny an access request by role and action.
#  @param role    Requesting role.
#  @param action  Requested action.
#  @param record  Full record.
#  @return Dict with status and, if allowed, the minimized data.
def request(role,action,record):
    if action not in ALLOWED.get(role,set()):return {"status":"denied"}
    out=minimize(record)
    if action=="diagnostic":out["fault_code"]=record["fault_code"]
    return {"status":"allowed","data":out}
## @brief Print the outcome of each example request.
def main():
    record={"device":"DEMO-01","temperature_c":22,"sample_count":4,"fault_code":"NONE","operator":"FICTIONAL","location_note":"PRIVATE-DEMO"}
    for r,a in (("reader","summary"),("reader","diagnostic"),("maintainer","diagnostic"),("unknown","summary")):
        print(r,a,request(r,a,record))
if __name__=="__main__":main()
