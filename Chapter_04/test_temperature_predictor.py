# SPDX-License-Identifier: MIT
## @file test_temperature_predictor.py
# @brief AI from the Ground Up - Chapter 4.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Small tests for calculation and input validation."""
import unittest
from pathlib import Path
from temperature_predictor import (
    predict_temperature, mean_absolute_error, read_samples
)

## @brief Unit tests for the Chapter 4 temperature predictor.
class PredictorTests(unittest.TestCase):
    ## @brief Test: known prediction.
    def test_known_prediction(self):
        self.assertAlmostEqual(predict_temperature(75), 50.0)

    ## @brief Test: zero and full load.
    def test_zero_and_full_load(self):
        self.assertAlmostEqual(predict_temperature(0), 20.0)
        self.assertAlmostEqual(predict_temperature(100), 60.0)

    ## @brief Test: mean absolute error.
    def test_mean_absolute_error(self):
        self.assertAlmostEqual(mean_absolute_error([4, 8], [5, 6]), 1.5)

    ## @brief Test: empty and mismatched.
    def test_empty_and_mismatched(self):
        with self.assertRaises(ValueError):
            mean_absolute_error([], [])
        with self.assertRaises(ValueError):
            mean_absolute_error([1], [1, 2])

    ## @brief Test: input validation.
    def test_input_validation(self):
        valid, rejected = read_samples(Path(__file__).parent / "equipment_samples.csv")
        self.assertEqual(len(valid), 8)
        self.assertEqual(len(rejected), 4)
        self.assertEqual([line for line, reason in rejected], [10, 11, 12, 13])

if __name__ == "__main__":
    unittest.main()
