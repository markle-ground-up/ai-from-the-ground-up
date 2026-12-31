# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 38.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from deployment_project import *
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: predictions.
    def test_predictions(self):
        m=load_model(Path(__file__).with_name("model.json"))
        self.assertEqual(predict(m,{"temperature_c":20,"vibration_index":2})["label"],0)
        self.assertEqual(predict(m,{"temperature_c":30,"vibration_index":4})["label"],1)
    ## @brief Test: inputs.
    def test_inputs(self):
        for row in ({"temperature_c":100,"vibration_index":2},{"temperature_c":20},{"temperature_c":float("nan"),"vibration_index":1}):
            with self.assertRaises(ValueError):predict(MODEL,row)
