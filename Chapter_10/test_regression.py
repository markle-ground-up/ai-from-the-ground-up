# SPDX-License-Identifier: MIT
## @file test_regression.py
# @brief AI from the Ground Up - Chapter 10.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from simple_regression import fit_manual,HERE
## @brief Unit tests for simple_regression.py.
class TestOLS(unittest.TestCase):
    ## @brief Test: toy.
    def test_toy(self):
        b,w=fit_manual([25,50,75],[31,39,51])
        self.assertAlmostEqual(b,61/3)
        self.assertAlmostEqual(w,.4)
        self.assertAlmostEqual(sum((np.array([31,39,51])-b-w*np.array([25,50,75]))**2),8/3)
    ## @brief Test: residuals.
    def test_residuals(self):
        x=np.array([25,50,75]);y=np.array([31,39,51]);b,w=fit_manual(x,y)
        e=y-b-w*x
        self.assertAlmostEqual(e.sum(),0)
        self.assertAlmostEqual(x@e,0)
    ## @brief Test: constant.
    def test_constant(self):
        with self.assertRaises(ValueError):fit_manual([1,1],[1,2])
    ## @brief Test: library.
    def test_library(self):
        d=pd.read_csv(HERE/"motor_readings.csv")
        train=d[((d.reading_id-1)%16)//4<3]
        b,w=fit_manual(train.load_percent,train.observed_temp_c)
        m=LinearRegression().fit(train[["load_percent"]],train.observed_temp_c)
        np.testing.assert_allclose([b,w],[m.intercept_,m.coef_[0]])
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        with self.assertRaises(ValueError): fit_manual([1,2,float('nan')],[1,2,3])
if __name__=="__main__": unittest.main()
