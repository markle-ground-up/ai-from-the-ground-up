# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 18.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
from pipelines_project import split,tune,semi_supervised,pipeline,margin_report
## @brief Unit tests for pipelines_project.py.
class TestPipeline(unittest.TestCase):
    ## @brief Test: split.
    def test_split(self):
        Xtr,Xte,ytr,yte=split()
        self.assertEqual((Xtr.shape,Xte.shape),((480,6),(120,6)))
        self.assertEqual(set(ytr),{0,1,2})
    ## @brief Test: pipeline.
    def test_pipeline(self):
        Xtr,Xte,ytr,yte=split()
        model=pipeline().fit(Xtr,ytr)
        self.assertFalse(np.isnan(model[:-1].transform(Xte)).any())
        self.assertEqual(len(model.predict(Xte)),120)
    ## @brief Test: grid.
    def test_grid(self):
        r,b,cv,f,a=tune()
        self.assertEqual(len(r),12)
        self.assertEqual(b,{"model__kernel":"rbf","model__C":1,"model__gamma":.1})
        self.assertAlmostEqual(f,.93064497288277)
        self.assertAlmostEqual(a,112/120)
        # The winning margin is far inside fold-to-fold variation: the top
        # configurations are tied, and the report must keep saying so.
        m=margin_report(r)
        self.assertLess(m["margin"],0.001)
        self.assertGreater(m["best_std"],50*m["margin"])
        self.assertGreater(len(m["tied_params"]),1)
    ## @brief Test: semi.
    def test_semi(self):
        n,p,b,s=semi_supervised()
        self.assertEqual((n,p),(120,306))
        self.assertLess(s,b)
if __name__=="__main__":unittest.main()
