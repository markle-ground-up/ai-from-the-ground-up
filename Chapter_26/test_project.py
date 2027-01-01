# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 26.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
from cnn_project import patches,init,loss_grad,data,train,forward,wilson,MLP_TEST_CORRECT
## @brief Unit tests for cnn_project.py.
class Tests(unittest.TestCase):
    ## @brief Test: patches.
    def test_patches(self):
        a=patches(np.arange(64).reshape(1,8,8))
        self.assertEqual(a.shape,(1,36,9))
        np.testing.assert_array_equal(a[0,0],[0,1,2,8,9,10,16,17,18])
    ## @brief Test: gradient.
    def test_gradient(self):
        A,y,*_=data();p=init();l,g=loss_grad(A[:2],y[:2],p);eps=1e-5
        for a,b in zip(p,g):
            idx=(0,)*a.ndim;v=a[idx];a[idx]=v+eps;l1=loss_grad(A[:2],y[:2],p)[0];a[idx]=v-eps;l2=loss_grad(A[:2],y[:2],p)[0];a[idx]=v
            self.assertAlmostEqual((l1-l2)/(2*eps),b[idx],places=5)
    ## @brief Test: fit.
    def test_fit(self):
        A,y,tr,va,te=data();p=train();self.assertEqual(sum(v.size for v in p),2970)
        self.assertAlmostEqual(np.mean(forward(A[te],p)[2].argmax(1)==y[te]),345/360)
    ## @brief Test: the CNN-MLP margin is one image and the intervals overlap.
    def test_margin_interval(self):
        for a,b in zip(init(),init(seed=26)):np.testing.assert_array_equal(a,b)
        lo,hi=wilson(345,360);mlo,mhi=wilson(MLP_TEST_CORRECT,360)
        self.assertEqual(345-MLP_TEST_CORRECT,1)
        self.assertLess(lo,345/360);self.assertGreater(hi,345/360)
        self.assertLess(max(lo,mlo),min(hi,mhi))
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        for bad in ((0,0),(361,360),(-1,10)):
            with self.assertRaises(ValueError): wilson(*bad)
