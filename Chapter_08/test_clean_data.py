# SPDX-License-Identifier: MIT
## @file test_clean_data.py
# @brief AI from the Ground Up - Chapter 8.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import pandas as pd
import numpy as np
from clean_data import load_raw,inspect,fixed_mae,leakage_demo

## @brief Unit tests for clean_data.py.
class TestCleaning(unittest.TestCase):
    ## @brief Prepare the data shared by each test.
    def setUp(self):
        self.raw=load_raw()
        self.complete,self.missing,self.audit=inspect(self.raw)
    ## @brief Test: counts.
    def test_counts(self):
        self.assertEqual(len(self.raw),50)
        self.assertEqual(len(self.complete),40)
        self.assertEqual(len(self.missing),1)
        self.assertEqual(self.audit["status"].value_counts().to_dict(),
            {"eligible":40,"conflicting_id":2,"invalid_load":2,
             "invalid_target":2,"exact_duplicate":1,"review_temperature":1,
             "invalid_motor":1,"missing_load":1})
    ## @brief Test: original.
    def test_original(self):
        self.assertEqual(self.raw.loc[7,"motor_id"]," a ")
        self.assertEqual(self.complete.loc[7,"motor_id"],"A")
        pd.testing.assert_frame_equal(self.raw,load_raw())
    ## @brief Test: unique.
    def test_unique(self):
        self.assertTrue(self.complete["reading_id"].is_unique)
        self.assertNotIn("7",self.complete["reading_id"].tolist())
    ## @brief Test: valid.
    def test_valid(self):
        self.assertTrue(self.complete["load_percent"].between(0,100).all())
        self.assertTrue(np.isfinite(self.complete["observed_temp_c"]).all())
    ## @brief Test: missing only.
    def test_missing_only(self):
        self.assertEqual(self.missing["reading_id"].tolist(),["2"])
        self.assertTrue(self.missing["load_percent"].isna().all())
    ## @brief Test: mae.
    def test_mae(self):
        self.assertAlmostEqual(fixed_mae(self.complete),1.375)
        estimated=self.missing.copy()
        estimated["load_percent"]=self.complete["load_percent"].median()
        combined=pd.concat([self.complete,estimated])
        self.assertAlmostEqual(fixed_mae(combined),67.5/41)
    ## @brief Test: leakage.
    def test_leakage(self):
        tr,te,correct,wrong=leakage_demo()
        np.testing.assert_allclose(tr,[20,40,60,40])
        np.testing.assert_allclose(te,[100,40])
        self.assertEqual(correct,40)
        self.assertEqual(wrong,55)

if __name__=="__main__":
    unittest.main()
