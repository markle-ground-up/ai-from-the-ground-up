# SPDX-License-Identifier: MIT
## @file test_logistic.py
# @brief AI from the Ground Up - Chapter 13.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
from logistic_project import sigmoid,generate,fit,FEATURES
## @brief Unit tests for logistic_project.py.
class TestLogistic(unittest.TestCase):
    ## @brief Test: sigmoid.
    def test_sigmoid(self):
        np.testing.assert_allclose(sigmoid([-2,0,2]),[.119202922,.5,.880797078])
    ## @brief Test: stability.
    def test_stability(self):
        np.testing.assert_allclose(sigmoid([-1000,1000]),[0,1])
    ## @brief Test: split.
    def test_split(self):
        _,tr,te=fit(generate());self.assertEqual((len(tr),len(te)),(180,60))
        self.assertFalse(set(tr.reading_id)&set(te.reading_id))
    ## @brief Test: probability.
    def test_probability(self):
        m,tr,te=fit(generate());p=m.predict_proba(te[FEATURES]);np.testing.assert_allclose(p.sum(axis=1),1)
        np.testing.assert_array_equal((p[:,1]>=.5).astype(int),m.predict(te[FEATURES]))
    ## @brief Test: logit.
    def test_logit(self):
        m,tr,te=fit(generate());np.testing.assert_allclose(sigmoid(m.decision_function(te[FEATURES])),m.predict_proba(te[FEATURES])[:,1])
if __name__=="__main__":unittest.main()
