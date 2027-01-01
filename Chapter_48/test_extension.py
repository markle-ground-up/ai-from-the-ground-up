# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 48.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from itertools import product
from extension_project import allowed, ROLES, ACTIONS, EXPECTED_ALLOWED
## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: exhaustive.
    def test_exhaustive(self):
        for r, a in product(ROLES, ACTIONS):
            self.assertEqual(allowed(r, a), (r, a) in EXPECTED_ALLOWED, (r, a))
    ## @brief Test: a change to the real policy is detected (added 1 January 2027).
    def test_uses_real_policy(self):
        import security_project
        saved = {k: set(v) for k, v in security_project.POLICY.items()}
        try:
            security_project.POLICY["viewer"].add("delete_record")
            self.assertTrue(allowed("viewer", "delete_record"))
            self.assertNotEqual(allowed("viewer", "delete_record"), ("viewer", "delete_record") in EXPECTED_ALLOWED)
        finally:
            security_project.POLICY.clear(); security_project.POLICY.update(saved)
if __name__ == "__main__": unittest.main()
