# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 38.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from extension_project import psi, proportions, REFERENCE, NEW_WINDOW
## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: identical is zero.
    def test_identical_is_zero(self): self.assertAlmostEqual(psi(REFERENCE, REFERENCE), 0.0)
    ## @brief Test: shift detected.
    def test_shift_detected(self): self.assertGreater(psi(REFERENCE, NEW_WINDOW), 0.25)
    ## @brief Test: proportions sum.
    def test_proportions_sum(self): self.assertAlmostEqual(sum(proportions([20, 22, 25, 30])), 1.0)
if __name__ == "__main__": unittest.main()
