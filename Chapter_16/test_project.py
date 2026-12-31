# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 16.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
from svm_bayes_project import split,compare
## @brief Unit tests for svm_bayes_project.py.
class TestProject(unittest.TestCase):
    ## @brief Test: split.
    def test_split(self):
        X,y,tr,va,te=split()
        self.assertEqual((len(tr),len(va),len(te)),(1077,360,360))
        self.assertEqual(len(set(np.r_[tr,va,te])),1797)
    ## @brief Test: results.
    def test_results(self):
        r,b,p=compare()
        self.assertEqual(len(r),4);self.assertEqual(b,"Linear SVM")
        self.assertEqual(sum(p.actual==p.predicted),351)
    ## @brief Test: bayes.
    def test_bayes(self):
        self.assertAlmostEqual(.24/(.24+.084),.74074074074)
    ## @brief Test: distance.
    def test_distance(self):
        self.assertEqual((3*2+4*3-10)/np.linalg.norm([3,4]),1.6)
if __name__=="__main__":unittest.main()
