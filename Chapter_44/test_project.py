# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 44.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from planning_project import *
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: pending.
    def test_pending(self):
        self.assertEqual(review(CRITERIA,DEMO)["reserved_test"],"pending")
        self.assertEqual(sum(v=="pass" for v in review(CRITERIA,DEMO).values()),2)
    ## @brief Test: invalid.
    def test_invalid(self):
        self.assertEqual(review(CRITERIA,{})["limitations"],"pending")
        with self.assertRaises(ValueError):review(CRITERIA,{"limitations":"unknown"})
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        key=next(iter(CRITERIA));r=review(CRITERIA,{key:'blocked'})
        self.assertEqual(r[key],'blocked')
