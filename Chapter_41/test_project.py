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
    ## @brief Test: trivial baselines on the same cost (added 1 January 2027).
    def test_baselines(self):
        self.assertEqual(evaluate(VALID,float("-inf"))["cost"],4)   # alert-all
        self.assertEqual(evaluate(VALID,float("inf"))["cost"],12)   # alert-none
        self.assertEqual(evaluate(TEST,float("-inf"))["cost"],6)
        self.assertEqual(evaluate(TEST,float("inf"))["cost"],12)
    ## @brief Test: the wider search over every validation score (added 1 January 2027).
    def test_wider_search(self):
        self.assertEqual(candidate_thresholds(VALID),[2,3,4,5,6,8])
        self.assertEqual(select_threshold(VALID),3)
        self.assertEqual(evaluate(VALID,3)["cost"],3)
        self.assertEqual(evaluate(TEST,3)["cost"],7)                 # no better than the book's 3.5 on test
    ## @brief Test: prevalence transfer (added 1 January 2027).
    def test_prevalence_transfer(self):
        self.assertAlmostEqual(specificity(TEST,3.5),0.5)
        self.assertAlmostEqual(precision_at_prevalence(0.75,0.5,0.40),0.5)   # reproduces test precision
        self.assertAlmostEqual(precision_at_prevalence(0.75,0.5,0.01),0.0075/0.5025)
        with self.assertRaises(ValueError):
            precision_at_prevalence(0.75,0.5,1.1)
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        with self.assertRaises(ValueError): evaluate([],3.5)
        with self.assertRaises(ValueError): evaluate([(1,2)],3.5)
