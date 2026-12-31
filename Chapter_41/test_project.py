# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 41.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from detection_project import *
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: selection.
    def test_selection(self):
        base=fit(TRAIN);self.assertEqual(base,4.5)
        self.assertEqual(min([base-1,base,base+1],key=lambda t:evaluate(VALID,t)["cost"]),3.5)
    ## @brief Test: metrics.
    def test_metrics(self):
        m=evaluate(TEST,3.5)
        self.assertEqual([m[k] for k in ("TP","TN","FP","FN")],[3,3,3,1])
        self.assertAlmostEqual(m["f1"],0.6);self.assertEqual(m["cost"],6)
