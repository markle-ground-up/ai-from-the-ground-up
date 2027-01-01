# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 27.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
from sequence_project import data,init,loss_grads,train,forward,rmse,diagnostics
## @brief Unit tests for sequence_project.py.
class Tests(unittest.TestCase):
    ## @brief Test: split.
    def test_split(self):
        X,y,tr,va,te,mu,std=data();self.assertEqual((tr.sum(),va.sum(),te.sum()),(708,240,240))
    ## @brief Test: gradient.
    def test_gradient(self):
        X,y,*_=data();X=X[:3];y=y[:3];p=init();l,g=loss_grads(X,y,p);eps=1e-5
        for a,b in zip(p,g):
            idx=(0,)*a.ndim;v=a[idx];a[idx]=v+eps;l1=loss_grads(X,y,p)[0];a[idx]=v-eps;l2=loss_grads(X,y,p)[0];a[idx]=v
            self.assertAlmostEqual((l1-l2)/(2*eps),b[idx],places=6)
    ## @brief Test: fit.
    def test_fit(self):
        X,y,tr,va,te,mu,std=data();p=train()
        self.assertEqual(sum(v.size for v in p),89)
        self.assertAlmostEqual(np.sqrt(np.mean((forward(X[te],p)[1]-y[te])**2))*std,.1210541124,places=5)
    ## @brief Test: the default initialization is the original configuration, and
    #  the diagnostics expose the small recurrent spectral radius behind the
    #  RNN's poor result (see README, "Reading the result").
    def test_diagnostics(self):
        for a,b in zip(init(),init(seed=27,wscale=.15)):np.testing.assert_array_equal(a,b)
        d=diagnostics(init())
        self.assertLess(d["spectral_radius_W"],0.5)
        self.assertGreater(d["grad_norm"],0)
        self.assertAlmostEqual(rmse(np.array([1.,2.]),np.array([1.,2.]),2.),0.)
