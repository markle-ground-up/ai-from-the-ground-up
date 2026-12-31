# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 40.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from risk_project import *
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: rank.
    def test_rank(self):
        self.assertEqual([priority(r["likelihood"],r["impact"]) for r in ranked(REGISTER)],[9,6,4,2])
    ## @brief Test: bounds.
    def test_bounds(self):
        for x in (0,4,True,1.5):
            with self.assertRaises(ValueError):priority(x,3)
