# SPDX-License-Identifier: MIT
## @file test_hardened.py
# @brief AI from the Ground Up - Chapter 43.
# @author Brian A. Markle
# @date 1 January 2027
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from guard_hardened import ApprovalAuthority, Guard, CATALOG

## @brief Unit tests for guard_hardened.py (fictional principals/documents).
class Tests(unittest.TestCase):
    def setUp(self):
        self.authority = ApprovalAuthority()
        self.guard = Guard(self.authority)
        self.answer = CATALOG["D1"]["text"]
    def token(self, **kw):
        args = dict(principal="reviewer-ana", action="read_summary", source="D1",
                    answer=self.answer, now=100)
        args.update(kw)
        return self.authority.issue(**args)
    ## @brief Test: bound approval releases exactly the approved answer.
    def test_release(self):
        result = self.guard.review("reviewer-ana", "read_summary", "D1",
                                   self.token(), self.answer, 105)
        self.assertEqual(result["status"], "released")
    ## @brief Test: replay, wrong action/principal/answer and expiry are denied.
    def test_approval_binding_and_replay(self):
        token = self.token()
        self.guard.review("reviewer-ana", "read_summary", "D1", token, self.answer, 105)
        self.assertEqual(self.guard.review("reviewer-ana", "read_summary", "D1",
                                           token, self.answer, 105), {"status": "denied"})
        self.assertEqual(self.guard.audit_log[-1][3], "approval_replayed")
        wrong_action = self.token(action="other")
        self.assertEqual(self.guard.review("reviewer-ana", "read_summary", "D1",
                                           wrong_action, self.answer, 105), {"status": "denied"})
        self.assertEqual(self.guard.review("reviewer-ana", "read_summary", "D1",
                                           self.token(principal="viewer-ben"),
                                           self.answer, 105), {"status": "denied"})
        self.assertEqual(self.guard.review("reviewer-ana", "read_summary", "D1",
                                           self.token(), self.answer, 999), {"status": "denied"})
        self.assertEqual(self.guard.audit_log[-1][3], "approval_expired")
        forged = dict(self.token(), signature="0" * 64)
        self.assertEqual(self.guard.review("reviewer-ana", "read_summary", "D1",
                                           forged, self.answer, 105), {"status": "denied"})
    ## @brief Test: every refusal looks identical externally (no oracle).
    def test_uniform_denial_no_oracle(self):
        cases = [
            ("viewer-ben", "read_summary", "D1", self.token(), self.answer),
            ("reviewer-ana", "other", "D1", self.token(), self.answer),
            ("reviewer-ana", "read_summary", "D2", self.token(), CATALOG["D2"]["text"]),
            ("reviewer-ana", "read_summary", "D9", self.token(), "Unknown"),
            ("reviewer-ana", "read_summary", "D1", self.token(), "Wrong guess"),
            ("reviewer-ana", "read_summary", "D1", True, self.answer),
            ("reviewer-ana", "read_summary", "D1", "yes", self.answer),
        ]
        results = [self.guard.review(p, a, s, t, ans, 105) for p, a, s, t, ans in cases]
        self.assertTrue(all(r == {"status": "denied"} for r in results))
        reasons = [entry[3] for entry in self.guard.audit_log]
        self.assertGreaterEqual(len(set(reasons)), 5)  # detail kept internally
    ## @brief Test: malformed input gets the uniform denial, never a crash (added 1 January 2027).
    def test_malformed_input_fails_closed(self):
        authority = ApprovalAuthority(); guard = Guard(authority)
        answer = CATALOG["D1"]["text"]
        token = authority.issue("reviewer-ana", "read_summary", "D1", answer, now=100)
        bad_cases = [
            (["reviewer-ana"], "read_summary", "D1", token, answer, 100),
            ("reviewer-ana", ["read_summary"], "D1", token, answer, 100),
            ("reviewer-ana", "read_summary", ["D1"], token, answer, 100),
            ("reviewer-ana", "read_summary", "D1", token, None, 100),
            ("reviewer-ana", "read_summary", "D1", token, answer, None),
            ("reviewer-ana", "read_summary", "D1", token, answer, True),
            ("reviewer-ana", "read_summary", "D1", dict(token, signature=5), answer, 100),
            ("reviewer-ana", "read_summary", "D1", dict(token, expires="200"), answer, 100),
            ("reviewer-ana", "read_summary", "D1", dict(token, nonce=["n"]), answer, 100),
            ("reviewer-ana", "read_summary", "D1", "token", answer, 100),
        ]
        for case in bad_cases:
            self.assertEqual(guard.review(*case), {"status": "denied"})
        # The genuine token still works afterwards.
        self.assertEqual(guard.review("reviewer-ana", "read_summary", "D1", token, answer, 105)["status"],
                         "released")
    ## @brief Test: NaN time, an infinite expiry and a non-ASCII signature are denied (added 1 January 2027).
    def test_nonfinite_and_nonascii_denied(self):
        authority = ApprovalAuthority(); guard = Guard(authority)
        answer = CATALOG["D1"]["text"]
        token = authority.issue("reviewer-ana", "read_summary", "D1", answer, now=100)
        self.assertEqual(guard.review("reviewer-ana", "read_summary", "D1", token, answer, float("nan")), {"status": "denied"})
        self.assertEqual(guard.review("reviewer-ana", "read_summary", "D1", dict(token, expires=float("inf")), answer, 105), {"status": "denied"})
        self.assertEqual(guard.review("reviewer-ana", "read_summary", "D1", dict(token, signature="é"), answer, 105), {"status": "denied"})
        self.assertEqual(guard.review("reviewer-ana", "read_summary", "D1", token, answer, 105)["status"], "released")
    ## @brief Test: huge integer times do not crash the fail-closed path (added 1 January 2027).
    def test_huge_int_time(self):
        authority = ApprovalAuthority(); guard = Guard(authority)
        answer = CATALOG["D1"]["text"]
        token = authority.issue("reviewer-ana", "read_summary", "D1", answer, now=100)
        self.assertEqual(guard.review("reviewer-ana", "read_summary", "D1", token, answer, 10**400), {"status": "denied"})
        big = authority.issue("reviewer-ana", "read_summary", "D1", answer, now=10**400)
        self.assertEqual(guard.review("reviewer-ana", "read_summary", "D1", big, answer, 10**400)["status"], "released")

