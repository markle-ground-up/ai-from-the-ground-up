# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 21.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
from pca_project import manual,compare,split
## @brief Unit tests for pca_project.py.
class Tests(unittest.TestCase):
    ## @brief Test: manual.
    def test_manual(self):
        mean,lam,V=manual(np.array([[-1,-2],[0,0],[1,2]]))
        np.testing.assert_allclose(lam,[5,0],atol=1e-10)
        np.testing.assert_allclose(V.T@V,np.eye(2),atol=1e-10)
    ## @brief Test: split.
    def test_split(self):
        X,y,tr,te=split()
        self.assertEqual((X.shape,len(tr),len(te)),((1797,64),1437,360))
        self.assertEqual(len(np.intersect1d(tr,te)),0)
    ## @brief Test: reconstruction.
    def test_reconstruction(self):
        r,X,rec,v=compare()
        self.assertTrue((np.diff(r.test_pixel_MSE)<=0).all())
        self.assertAlmostEqual(r.train_variance_ratio.iloc[2],.849352,places=5)
        np.testing.assert_allclose(rec[64],X,atol=1e-10)
    ## @brief Test: malformed input is refused (added 1 January 2027).
    def test_input_checks_2027(self):
        with self.assertRaises(ValueError): manual(np.zeros((1,3)))
if __name__=="__main__":unittest.main()
