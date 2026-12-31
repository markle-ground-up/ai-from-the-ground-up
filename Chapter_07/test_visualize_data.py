# SPDX-License-Identifier: MIT
## @file test_visualize_data.py
# @brief AI from the Ground Up - Chapter 7.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from visualize_data import load_data, PLOTS, nonlinear

## @brief Unit tests for visualize_data.py.
class TestVisuals(unittest.TestCase):
    ## @brief Prepare the data shared by each test.
    def setUp(self): self.d = load_data()
    ## @brief Test: data.
    def test_data(self):
        self.assertEqual(len(self.d),48)
        self.assertEqual(self.d.groupby("motor_id").size().tolist(),[16]*3)
    ## @brief Test: residual.
    def test_residual(self):
        np.testing.assert_allclose(self.d.groupby("motor_id")["residual_c"].mean(),[-1,0,2])
    ## @brief Test: mae.
    def test_mae(self):
        np.testing.assert_allclose(self.d.groupby("motor_id")["abs_error_c"].mean(),[1.25,1,2])
    ## @brief Test: histogram.
    def test_histogram(self):
        for edges in [np.arange(20,71,10),np.arange(20,71,5)]:
            self.assertEqual(np.histogram(self.d["observed_temp_c"],bins=edges)[0].sum(),48)
    ## @brief Test: correlation.
    def test_correlation(self):
        self.assertAlmostEqual(self.d["load_percent"].corr(self.d["predicted_temp_c"]),1)
        self.assertAlmostEqual(self.d["load_percent"].corr(self.d["residual_c"]),0)
        x=np.arange(-3,4)
        self.assertAlmostEqual(np.corrcoef(x,x**2)[0,1],0)
    ## @brief Test: plots.
    def test_plots(self):
        for name, f in PLOTS.items():
            with self.subTest(name=name):
                fig=f(self.d); fig.canvas.draw(); self.assertTrue(fig.axes); plt.close(fig)
        fig=nonlinear(); fig.canvas.draw(); plt.close(fig)

if __name__ == "__main__":
    unittest.main()
