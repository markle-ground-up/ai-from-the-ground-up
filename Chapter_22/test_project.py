# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 22.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
from anomaly_project import data,compare
## @brief Unit tests for anomaly_project.py.
class Tests(unittest.TestCase):
    ## @brief Test: split.
    def test_split(self):
        tr,c,X,y=data()
        self.assertEqual((len(tr),len(c),len(X),sum(y)),(400,100,200,20))
    ## @brief Test: results.
    def test_results(self):
        r,_=compare();r=r.set_index("model")
        self.assertEqual(r.loc["Max absolute z","FN"],4)
        self.assertEqual(r.loc["Isolation forest","TP"],20)
        self.assertEqual(r.loc["LOF novelty","FP"],7)
        self.assertAlmostEqual(r.loc["LOF novelty","ROC_AUC"],1)
    ## @brief Test: mahalanobis.
    def test_mahalanobis(self):
        x=np.array([1,-1]);S=np.array([[1,.9],[.9,1]])
        self.assertAlmostEqual(x@np.linalg.inv(S)@x,20)
    ## @brief Test: lof.
    def test_lof(self):
        self.assertAlmostEqual(((2/3+1/2)/2)/(2/13),91/24)
if __name__=="__main__":unittest.main()
