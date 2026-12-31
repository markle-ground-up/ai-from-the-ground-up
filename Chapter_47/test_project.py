# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 47.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from embedded_project import *
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: cases.
    def test_cases(self):
        self.assertEqual([infer(r) for r in SAMPLES],EXPECTED)
    ## @brief Test: bounds.
    def test_bounds(self):
        self.assertIsNone(infer(None))
        for row in ((128,0),(1.5,0),(1,)):
            with self.assertRaises(ValueError):infer(row)
