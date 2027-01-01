# SPDX-License-Identifier: MIT
## @file test_evaluation.py
# @brief AI from the Ground Up - Chapter 12.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
from evaluate_regression import metrics,descent,compare,adjusted_r2,margin_report
from property_models import generate
## @brief Unit tests for this chapter's programs.
class TestEvaluation(unittest.TestCase):
    ## @brief Test: metrics.
    def test_metrics(self):
        m=metrics([1,2,3],[1,2,4])
        self.assertAlmostEqual(m["mae"],1/3);self.assertAlmostEqual(m["rmse"],np.sqrt(1/3));self.assertAlmostEqual(m["r2"],.5)
    ## @brief Test: negative r2.
    def test_negative_r2(self):self.assertLess(metrics([1,2,3],[4,4,4])["r2"],0)
    ## @brief Test: descent.
    def test_descent(self):
        b,w,h=descent();np.testing.assert_allclose([b,w],[121/3,10],atol=1e-7);self.assertLess(h[-1],h[0])
    ## @brief Test: adjusted r2.
    def test_adjusted_r2(self):
        self.assertAlmostEqual(adjusted_r2(.86,100,15),.835)
        self.assertGreater(adjusted_r2(.855,100,5),adjusted_r2(.86,100,15))
    ## @brief Test: adjusted degrees.
    def test_adjusted_degrees(self):
        with self.assertRaises(ValueError): adjusted_r2(.5,5,4)
    ## @brief Test: adjusted intercept only.
    def test_adjusted_intercept_only(self):
        self.assertEqual(adjusted_r2(0.,100,0),0.)
    ## @brief Test: selection.
    def test_selection(self):
        table,winner,result,p=compare(generate())
        self.assertEqual(winner,table.iloc[0]["model"]);self.assertEqual(len(p),48);self.assertTrue(np.isfinite(list(result.values())).all())
    ## @brief Test: the winning margin is reported as the tie it is.
    def test_margin_is_a_tie(self):
        d=generate();table,winner,result,p=compare(d);r=margin_report(d,table)
        self.assertEqual((r["first"],r["val_rows"],r["splits"]),(winner,48,20))
        self.assertLess(r["margin"],0.01)
        self.assertGreater(r["paired_se"],10*r["margin"])
        self.assertTrue(0<r["first_wins"]<r["splits"])
if __name__=="__main__":unittest.main()
