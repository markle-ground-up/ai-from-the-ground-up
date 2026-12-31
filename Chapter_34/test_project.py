# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 34.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from agent_project import *
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: permissions.
    def test_permissions(self):
        self.assertEqual(workflow("open",False)[0],"awaiting_approval");self.assertIsNone(workflow("open",False)[2])
        self.assertEqual(workflow("open",True)[2]["source"],"D1")
    ## @brief Test: budget.
    def test_budget(self):
        for b in range(3):
            s,t,r=workflow("open",True,b);self.assertEqual(s,"budget_exhausted");self.assertLessEqual(len(t),b);self.assertIsNone(r)
        self.assertEqual(workflow("parking",True)[0],"insufficient_evidence")
