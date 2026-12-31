# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 25.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
from framework_project import data,train_numpy,evaluate
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: split.
    def test_split(self):
        X,y,tr,va,te=data()
        self.assertEqual(tuple(map(len,(tr,va,te))),(1077,360,360))
        self.assertEqual(len(set(np.r_[tr,va,te])),1797)
    ## @brief Test: numpy.
    def test_numpy(self):
        X,y,tr,va,te=data();p,_=train_numpy()
        self.assertEqual(sum(v.size for v in p),2410)
        self.assertAlmostEqual(evaluate(X[te],y[te],p)[1],344/360)
