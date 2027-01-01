# SPDX-License-Identifier: MIT
## @file test_authorization.py
# @brief AI from the Ground Up - Chapter 40.
# @author Brian A. Markle
# @date 1 January 2027
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.


import unittest
from authorization_project import AUTHORIZATION, CASES, check_scope

## @brief Unit tests for authorization_project.py (fictional targets only).
class T(unittest.TestCase):
    ## @brief Test: the one fully authorized fictional request is in scope.
    def test_in_scope(self):
        self.assertEqual(check_scope(CASES[0]), (True, "in scope"))
    ## @brief Test: wrong target, unlisted action and expired window are out.
    def test_out_of_scope_reasons(self):
        self.assertEqual(check_scope(CASES[1])[1], "action not in scope")
        self.assertEqual(check_scope(CASES[2])[1], "target not in scope")
        self.assertEqual(check_scope(CASES[3])[1], "outside authorized time window")
    ## @brief Test: verbal-only permission and missing approver never suffice.
    def test_written_permission_required(self):
        self.assertFalse(check_scope(CASES[0], dict(AUTHORIZATION, written=False))[0])
        self.assertFalse(check_scope(CASES[0], dict(AUTHORIZATION, written="yes"))[0])
        self.assertFalse(check_scope(CASES[0], dict(AUTHORIZATION, approver=""))[0])
    ## @brief Test: malformed requests and authorizations fail closed (added 1 January 2027).
    def test_malformed_input_fails_closed(self):
        for bad in ({}, {"target": "lab-web-01"}, None, "lab-web-01",
                    {"target": "lab-web-01", "action": "read_logs", "day": "3"},
                    {"target": "lab-web-01", "action": "read_logs", "day": True},
                    {"target": ["lab-web-01"], "action": "read_logs", "day": 3}):
            self.assertEqual(check_scope(bad), (False, "malformed request"))
        for bad_auth in (None, dict(AUTHORIZATION, targets="lab-web-01"),
                         dict(AUTHORIZATION, valid_days=(1,)), {k: v for k, v in AUTHORIZATION.items() if k != "actions"}):
            self.assertFalse(check_scope(CASES[0], bad_auth)[0])
if __name__ == "__main__":
    unittest.main()
