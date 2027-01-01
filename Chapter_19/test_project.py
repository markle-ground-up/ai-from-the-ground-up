# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 19.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
from kmeans_project import lloyd_step,compare
## @brief Unit tests for kmeans_project.py.
class Tests(unittest.TestCase):
    ## @brief Test: step.
    def test_step(self):
        X=np.array([[0,0],[0,2],[6,0],[6,2]])
        ids,new=lloyd_step(X,X[[0,2]])
        np.testing.assert_array_equal(ids,[0,0,1,1])
        np.testing.assert_allclose(new,[[0,1],[6,1]])
        self.assertEqual(((X-new[ids])**2).sum(),4)
    ## @brief Test: compare.
    def test_compare(self):
        r,k,a,b,p=compare()
        self.assertEqual(k,3);self.assertAlmostEqual(a,1)
        self.assertLess(b,a)
        self.assertEqual(len(p),300)
    ## @brief Test: inertia.
    def test_inertia(self):
        r,*_=compare()
        self.assertTrue((np.diff(r.inertia)<=0).all())
    ## @brief Test: malformed input is refused (added 1 January 2027).
    def test_input_checks_2027(self):
        with self.assertRaises(ValueError): lloyd_step(np.zeros((3,2)),np.zeros((2,3)))
        with self.assertRaises(ValueError): lloyd_step(np.array([[np.nan,0.]]),np.zeros((1,2)))
if __name__=="__main__":unittest.main()
