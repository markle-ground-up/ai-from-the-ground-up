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
    ## @brief Test: selection sweeps every distinct validation score.
    def test_selection(self):
        self.assertEqual(fit(TRAIN),4.5)
        self.assertEqual(candidate_thresholds(VALID),[2,3,4,5,6,8])
        # The old candidates (3.5/4.5/5.5) missed threshold 3, whose
        # validation cost 3 beats alert-everything (cost 4); 3.5 cost 6.
        self.assertEqual(select_threshold(VALID),3)
        self.assertEqual(evaluate(VALID,3)["cost"],3)
        self.assertEqual(evaluate(VALID,3.5)["cost"],6)
    ## @brief Test: trivial baselines on the same cost metric.
    def test_baselines(self):
        self.assertEqual(evaluate(VALID,float("-inf"))["cost"],4)   # alert-all
        self.assertEqual(evaluate(VALID,float("inf"))["cost"],12)   # alert-none
        self.assertEqual(evaluate(TEST,float("-inf"))["cost"],6)
        self.assertEqual(evaluate(TEST,float("inf"))["cost"],12)
        self.assertAlmostEqual(evaluate(TEST,float("inf"))["accuracy"],0.6)
    ## @brief Test: metrics at the selected threshold.
    def test_metrics(self):
        m=evaluate(TEST,select_threshold(VALID))
        self.assertEqual([m[k] for k in ("TP","TN","FP","FN")],[3,2,4,1])
        self.assertAlmostEqual(m["precision"],3/7)
        self.assertAlmostEqual(m["recall"],0.75)
        self.assertAlmostEqual(m["specificity"],1/3)
        self.assertAlmostEqual(m["f1"],6/11);self.assertEqual(m["cost"],7)
    ## @brief Test: prevalence transfer bridges to the base-rate extension.
    def test_prevalence_transfer(self):
        m=evaluate(TEST,select_threshold(VALID))
        # At the test prevalence (40%) the transfer reproduces test precision.
        self.assertAlmostEqual(
            precision_at_prevalence(m["recall"],m["specificity"],0.40),3/7)
        # At 1% prevalence precision collapses to about 1.1% (the old
        # threshold 3.5, specificity 0.5, gave about 1.5%).
        self.assertAlmostEqual(
            precision_at_prevalence(m["recall"],m["specificity"],0.01),
            0.0075/0.6675)
        self.assertAlmostEqual(precision_at_prevalence(0.75,0.5,0.01),0.0075/0.5025)
        with self.assertRaises(ValueError):
            precision_at_prevalence(0.75,0.5,1.1)
if __name__=="__main__":unittest.main()
