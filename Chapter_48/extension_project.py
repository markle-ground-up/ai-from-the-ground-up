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
POLICY = {"viewer": {"summary"}, "maintainer": {"summary", "diagnostic"}}
ROLES = ["viewer", "maintainer", "unknown"]
ACTIONS = ["summary", "diagnostic", "delete_record"]
EXPECTED_ALLOWED = {("viewer", "summary"), ("maintainer", "summary"), ("maintainer", "diagnostic")}
AUTHORED = {("viewer", "summary"), ("viewer", "diagnostic"), ("maintainer", "diagnostic"),
            ("unknown", "summary"), ("maintainer", "delete_record")}

## @brief Check whether a role may perform an action.
#  @param role    Role.
#  @param action  Action.
#  @return True if allowed.
def allowed(role, action):
    return action in POLICY.get(role, set())

if __name__ == "__main__":
    combos = list(product(ROLES, ACTIONS))
    mismatches = [c for c in combos if allowed(*c) != (c in EXPECTED_ALLOWED)]
    print(f"combinations {len(combos)} authored_cases {len(AUTHORED)} not_covered {len(combos) - len(AUTHORED)}")
    print("uncovered:", ", ".join(f"{r}/{a}" for r, a in combos if (r, a) not in AUTHORED))
    print(f"mismatches {len(mismatches)}")
