# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 42.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from robustness_project import *
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: conditions.
    def test_conditions(self):
        self.assertEqual(evaluate("reference")["correct"],8)
        self.assertEqual(evaluate("calibration_offset")["correct"],6)
        self.assertEqual(evaluate("mixed_noise")["correct"],7)
    ## @brief Test: review.
    def test_review(self):
        self.assertIsNone(classify(-1));self.assertIsNone(classify(22,True))
        m=evaluate("calibration_offset",True)
        self.assertEqual((m["correct"],m["decided"]),(5,5))
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        self.assertIsNone(classify(True))
        self.assertIsNone(classify('22'))
