# SPDX-License-Identifier: MIT
## @file test_math_foundations.py
# @brief AI from the Ground Up - Chapter 5.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from math_foundations import *

## @brief Unit tests for math_foundations.py.
class TestMath(unittest.TestCase):
    ## @brief Test: dot.
    def test_dot(self):
        self.assertEqual(dot([1,2],[3,4]), 11)
        with self.assertRaises(ValueError): dot([1],[2,3])
    ## @brief Test: matrix.
    def test_matrix(self):
        self.assertEqual(matvec([[1,25],[1,50],[1,75]],[20,.4]),[30,40,50])
    ## @brief Test: distance.
    def test_distance(self):
        self.assertEqual(distance([1,2],[4,6]), 5)
    ## @brief Test: covariance.
    def test_covariance(self):
        self.assertAlmostEqual(covariance([25,50,75],[31,39,51]), 500/3)
    ## @brief Test: zscore.
    def test_zscore(self):
        self.assertEqual(zscore(50,40,5),2)
        with self.assertRaises(ValueError): zscore(50,40,0)
    ## @brief Test: errors.
    def test_errors(self):
        self.assertEqual(mse([30,40,50],[31,39,51]),1)
    ## @brief Test: gradient.
    def test_gradient(self):
        rows=[(.25,31),(.5,39),(.75,51)]
        old,db,dw=loss_and_gradient(rows,20,36)
        new,*_=loss_and_gradient(rows,20-.1*db,36-.1*dw)
        self.assertAlmostEqual(db,-14/3)
        self.assertAlmostEqual(dw,-8/3)
        self.assertLess(new,old)
        h=1e-5
        plus,*_=loss_and_gradient(rows,20+h,36)
        minus,*_=loss_and_gradient(rows,20-h,36)
        self.assertAlmostEqual((plus-minus)/(2*h),db,places=6)

if __name__ == "__main__":
    unittest.main()
