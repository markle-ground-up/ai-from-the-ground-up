# SPDX-License-Identifier: MIT
## @file test_property.py
# @brief AI from the Ground Up - Chapter 11.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from property_models import generate,split,evaluate,FEATURES,TARGET
## @brief Unit tests for property_models.py.
class TestMultiple(unittest.TestCase):
    ## @brief Test: split.
    def test_split(self):
        tr,v,t=split(generate());self.assertEqual((len(tr),len(v),len(t)),(144,48,48))
        self.assertEqual(len(set(tr.property_id)|set(v.property_id)|set(t.property_id)),240)
    ## @brief Test: lstsq.
    def test_lstsq(self):
        tr,_,_=split(generate()); A=np.column_stack([np.ones(len(tr)),tr[FEATURES]])
        theta,*_=np.linalg.lstsq(A,tr[TARGET],rcond=None)
        m=LinearRegression().fit(tr[FEATURES],tr[TARGET])
        np.testing.assert_allclose(theta,np.r_[m.intercept_,m.coef_])
    ## @brief Test: polynomial.
    def test_polynomial(self):
        p=PolynomialFeatures(2,include_bias=False).fit([[1,2,3]])
        self.assertEqual(p.n_output_features_,9)
    ## @brief Test: validation.
    def test_validation(self):
        r,*_=evaluate(generate());self.assertTrue(np.isfinite(r.iloc[:,1:].to_numpy()).all())
if __name__=="__main__":unittest.main()
