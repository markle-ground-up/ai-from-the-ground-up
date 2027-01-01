# SPDX-License-Identifier: MIT
## @file authorization_project.py
# @brief AI from the Ground Up - Chapter 40.
# @author Brian A. Markle
# @date 1 January 2027
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.


"""Authorization and scope exercise for ethical hacking fundamentals.

Fictional targets only. Nothing here connects to, scans, or tests any real
system: it practises the decision that must come first -- is this action,
on this target, at this time, covered by written authorization?

Rule practised throughout: only test systems you own or have explicit
written permission to test, and stay inside the agreed scope. If any
check fails, stop and ask the authorizing owner; do not improvise.
"""

# A fictional written authorization ("rules of engagement") for a lab the
# student owns. Times are fictional day numbers for hand-checking.
AUTHORIZATION = {
    "owner": "fictional lab owner",
    "written": True,
    "targets": {"lab-web-01", "lab-db-01"},
    "actions": {"read_logs", "review_config"},
    "valid_days": (1, 7),  # inclusive fictional window
    "approver": "fictional lab owner",
}

CHECKLIST = [
    "Written permission from the system owner is on file (not verbal only).",
    "Every target is named in the authorization; nothing else is in scope.",
    "Every action is named; unlisted actions (e.g. modifying data) are out.",
    "The work is inside the agreed time window.",
    "A named approver and a stop/escalation contact are recorded.",
    "Data handling, reporting, and cleanup expectations are agreed.",
]

## @brief Decide whether a fictional request is inside the authorized scope.
#  @param request        Dict with target, action and day.
#  @param authorization  Authorization dict like AUTHORIZATION.
#  @return (in_scope, reason) -- reason names the first failed check.
def check_scope(request, authorization=AUTHORIZATION):
    # Fail closed: a malformed request or authorization is refused, never a crash
    # and never "in scope" (added 1 January 2027).
    if not isinstance(authorization, dict):
        return False, "malformed authorization"
    if authorization.get("written") is not True:
        return False, "no written authorization"
    if not authorization.get("approver"):
        return False, "no named approver"
    if not isinstance(request, dict):
        return False, "malformed request"
    target, action, day = request.get("target"), request.get("action"), request.get("day")
    if not isinstance(target, str) or not isinstance(action, str):
        return False, "malformed request"
    if isinstance(day, bool) or not isinstance(day, int):
        return False, "malformed request"
    targets, actions = authorization.get("targets"), authorization.get("actions")
    window = authorization.get("valid_days")
    if not isinstance(targets, (set, frozenset)) or not isinstance(actions, (set, frozenset)) \
            or not (isinstance(window, tuple) and len(window) == 2
                    and all(isinstance(d, int) and not isinstance(d, bool) for d in window)):
        return False, "malformed authorization"
    if target not in targets:
        return False, "target not in scope"
    if action not in actions:
        return False, "action not in scope"
    low, high = window
    if not low <= day <= high:
        return False, "outside authorized time window"
    return True, "in scope"

CASES = [
    {"target": "lab-web-01", "action": "read_logs", "day": 3},
    {"target": "lab-web-01", "action": "modify_records", "day": 3},
    {"target": "neighbour-server", "action": "read_logs", "day": 3},
    {"target": "lab-db-01", "action": "review_config", "day": 9},
]

## @brief Print the checklist and the scope decision for each fictional case.
def main():
    print("written-authorization checklist (fictional lab):")
    for item in CHECKLIST:
        print("-", item)
    for case in CASES:
        in_scope, reason = check_scope(case)
        print(case["target"], case["action"], "day", case["day"],
              "->", "IN SCOPE" if in_scope else "OUT OF SCOPE", f"({reason})")
    verbal = dict(AUTHORIZATION, written=False)
    print("verbal permission only ->", check_scope(CASES[0], verbal)[1])

if __name__ == "__main__":
    main()
