# SPDX-License-Identifier: MIT
## @file extension_project.py
# @brief AI from the Ground Up - Chapter 48.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 48 extension: test every role-action combination of a small fictional policy, not just a few."""
from itertools import product
# Corrected 1 January 2027: test the real policy in security_project.py, not a copy,
# so a change to that policy shows up here as mismatches.
from security_project import POLICY, request
ROLES = ["viewer", "maintainer", "unknown"]
ACTIONS = ["summary", "diagnostic", "delete_record"]
EXPECTED_ALLOWED = {("viewer", "summary"), ("maintainer", "summary"), ("maintainer", "diagnostic")}
# The five authored cases of Section 48.3, placed in this 3 x 3 grid; the book's fifth case,
# maintainer/unknown action, is represented by maintainer/delete_record (an action outside the policy).
AUTHORED = {("viewer", "summary"), ("viewer", "diagnostic"), ("maintainer", "diagnostic"),
            ("unknown", "summary"), ("maintainer", "delete_record")}

## @brief Check whether a role may perform an action.
#  @param role    Role.
#  @param action  Action.
#  @return True if allowed.
def allowed(role, action):
    return request(role, action) is not None

if __name__ == "__main__":
    combos = list(product(ROLES, ACTIONS))
    mismatches = [c for c in combos if allowed(*c) != (c in EXPECTED_ALLOWED)]
    print(f"combinations {len(combos)} authored_cases {len(AUTHORED)} not_covered {len(combos) - len(AUTHORED)}")
    print("uncovered:", ", ".join(f"{r}/{a}" for r, a in combos if (r, a) not in AUTHORED))
    print(f"mismatches {len(mismatches)}")
