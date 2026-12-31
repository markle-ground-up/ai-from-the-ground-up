# SPDX-License-Identifier: MIT
## @file test_feature_project.py
# @brief AI from the Ground Up - Chapter 9.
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
from sklearn.preprocessing import MinMaxScaler,StandardScaler
from sklearn.feature_selection import VarianceThreshold
from feature_project import create_dataset,prepare,distance_demo,KEEP

## @brief Unit tests for feature_project.py.
class TestFeatures(unittest.TestCase):
    ## @brief Prepare the data shared by each test.
    def setUp(self):
        self.d=create_dataset()
        self.train,self.test,self.selector,self.scaler,self.encoder,self.Xtr,self.Xte=prepare(self.d)
    ## @brief Test: split.
    def test_split(self):
        self.assertEqual((len(self.train),len(self.test)),(36,12))
        self.assertFalse(set(self.train.reading_id)&set(self.test.reading_id))
    ## @brief Test: constant.
    def test_constant(self):
        self.assertNotIn("supply_rating_v",self.selector.get_feature_names_out())
        self.assertNotIn("load_fraction",self.Xtr.columns)
    ## @brief Test: training scaling.
    def test_training_scaling(self):
        np.testing.assert_allclose(self.scaler.mean_,self.train[KEEP].mean())
        np.testing.assert_allclose(self.Xtr[KEEP].mean(),0,atol=1e-10)
        np.testing.assert_allclose(self.Xtr[KEEP].var(ddof=0),1)
    ## @brief Test: no target.
    def test_no_target(self):
        self.assertEqual(self.Xtr.shape,(36,6))
        self.assertEqual(self.Xte.shape,(12,6))
        self.assertNotIn("observed_temp_c",self.Xtr.columns)
        self.assertNotIn("reading_id",self.Xtr.columns)
    ## @brief Test: distance.
    def test_distance(self):
        raw,scaled,_=distance_demo()
        self.assertEqual(raw.argmin(),0)
        self.assertEqual(scaled.argmin(),1)
    ## @brief Test: minmax.
    def test_minmax(self):
        np.testing.assert_allclose(MinMaxScaler().fit([[25],[100]]).transform([[50],[125]]).ravel(),[1/3,4/3])
    ## @brief Test: binary variance.
    def test_binary_variance(self):
        b=np.array([0,0,0,1])
        self.assertAlmostEqual(b.var(),.25*.75)
    ## @brief Test: label alignment.
    def test_label_alignment(self):
        self.assertTrue(self.Xtr.index.equals(self.train.index))
        self.assertTrue(self.Xte.index.equals(self.test.index))
        np.testing.assert_allclose(self.Xtr.filter(like="motor_id_").sum(axis=1),1)

if __name__=="__main__":
    unittest.main()
