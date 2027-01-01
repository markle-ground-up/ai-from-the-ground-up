# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 24.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
from xor_project import init,loss,grads,train,forward,Y
## @brief Unit tests for xor_project.py.
class TestXOR(unittest.TestCase):
    ## @brief Test: gradient.
    def test_gradient(self):
        p=init();g=grads(p);eps=1e-5
        for a,b in zip(p,g):
            for idx in np.ndindex(a.shape):
                v=a[idx];a[idx]=v+eps;l1=loss(p);a[idx]=v-eps;l2=loss(p);a[idx]=v
                self.assertAlmostEqual((l1-l2)/(2*eps),b[idx],places=6)
    ## @brief Test: training.
    def test_training(self):
        p,r=train();np.testing.assert_array_equal(forward(p)[2]>=.5,Y)
        self.assertLess(loss(p),.005)
    ## @brief Test: malformed input is refused (added 1 January 2027).
    def test_input_checks_2027(self):
        for bad in ({'steps':-1},{'lr':0},{'steps':True}):
            with self.assertRaises(ValueError): train(**bad)
