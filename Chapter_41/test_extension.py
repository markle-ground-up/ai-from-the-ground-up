# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 41.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from extension_project import rates
## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: one percent.
    def test_one_percent(self):
        e, tp, fp, prec = rates(0.01); self.assertEqual((e, tp, fp), (100, 90, 495)); self.assertAlmostEqual(prec, 90/585)
    ## @brief Test: precision rises with prevalence.
    def test_precision_rises_with_prevalence(self):
        self.assertLess(rates(0.01)[3], rates(0.5)[3])
if __name__ == "__main__": unittest.main()
