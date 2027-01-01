# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 17.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from classification_metrics import dataset,measure,precision_at_prevalence,all_negative_accuracy
from sklearn.metrics import roc_auc_score,average_precision_score
## @brief Unit tests for classification_metrics.py.
class TestMetrics(unittest.TestCase):
    ## @brief Test: counts.
    def test_counts(self):
        d=dataset();r=measure(d.actual,d.score)
        self.assertEqual([r[k] for k in ("TN","FP","FN","TP")],[74,6,6,14])
    ## @brief Test: formulas.
    def test_formulas(self):
        d=dataset();r=measure(d.actual,d.score)
        for k,v in dict(accuracy=.88,precision=.7,recall=.7,specificity=.925,f1=.7,balanced_accuracy=.8125,mcc=.625).items():
            self.assertAlmostEqual(r[k],v)
    ## @brief Test: auc.
    def test_auc(self):
        d=dataset()
        self.assertAlmostEqual(roc_auc_score(d.actual,d.score),.8175)
        self.assertAlmostEqual(average_precision_score(d.actual,d.score),.6434549674338825)
    ## @brief Test: threshold.
    def test_threshold(self):
        d=dataset()
        self.assertEqual([measure(d.actual,d.score,t)["TP"] for t in [.3,.5,.7]],[17,14,6])
    ## @brief Test: all-negative baseline.
    def test_baseline(self):
        d=dataset()
        # 80 of 100 are negative, so never alerting already scores 0.80.
        self.assertAlmostEqual(all_negative_accuracy(d.actual),.80)
    ## @brief Test: prevalence transfer.
    def test_prevalence_transfer(self):
        # Sensitivity 0.70, specificity 0.925 at threshold 0.5.
        self.assertAlmostEqual(precision_at_prevalence(.70,.925,.20),.70)
        self.assertAlmostEqual(precision_at_prevalence(.70,.925,.05),.035/.10625)
        self.assertAlmostEqual(precision_at_prevalence(.70,.925,.01),.007/.08125)
        self.assertAlmostEqual(precision_at_prevalence(.70,.925,.001),.0007/.075625)
        with self.assertRaises(ValueError):
            precision_at_prevalence(.70,.925,1.1)
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        for bad in ([],[0,2,2]):
            with self.assertRaises(ValueError): all_negative_accuracy(bad)
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")  # sklearn warns that only one class is present
            self.assertEqual(measure([1,1],[0.9,0.8])['specificity'],0.0)
if __name__=="__main__":unittest.main()
