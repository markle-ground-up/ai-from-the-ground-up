# SPDX-License-Identifier: MIT
## @file test_explore_data.py
# @brief AI from the Ground Up - Chapter 6.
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
from explore_data import HERE, validate, predict, summarize

## @brief Unit tests for explore_data.py.
class TestExploration(unittest.TestCase):
    ## @brief Test: matrix.
    def test_matrix(self):
        X = np.array([[1,25],[1,50],[1,75]])
        np.testing.assert_allclose(X @ [20,.4], [30,40,50])
    ## @brief Test: validation.
    def test_validation(self):
        raw = pd.read_csv(HERE / "equipment_samples.csv")
        original = raw.copy()
        valid, rejected = validate(raw)
        self.assertEqual((len(valid),len(rejected)), (8,4))
        self.assertEqual(list(rejected.index), [8,9,10,11])
        pd.testing.assert_frame_equal(raw, original)
    ## @brief Test: nonfinite.
    def test_nonfinite(self):
        raw = pd.DataFrame({"load_percent":[1,2,float("inf")],
                            "observed_temp_c":[float("nan"),float("inf"),3]})
        valid, rejected = validate(raw)
        self.assertEqual(len(valid),0)
    ## @brief Test: mae.
    def test_mae(self):
        clean, _ = validate(pd.read_csv(HERE / "equipment_samples.csv"))
        self.assertAlmostEqual(predict(clean)["abs_error_c"].mean(), .8125)
    ## @brief Test: group.
    def test_group(self):
        d, rejected = validate(pd.read_csv(HERE / "motor_readings.csv"))
        self.assertEqual(len(rejected), 0)
        r = summarize(predict(d))
        self.assertEqual(list(r["count"]), [16,16,16])
        np.testing.assert_allclose(r["mean_temp"], [44,45,47])
        np.testing.assert_allclose(r["mae"], [1.25,1,2])
    ## @brief Test: csv.
    def test_csv(self):
        d = pd.read_csv(HERE / "motor_readings.csv")
        self.assertEqual(d.shape, (48,4))
        self.assertTrue(d["reading_id"].is_unique)

if __name__ == "__main__":
    unittest.main()
