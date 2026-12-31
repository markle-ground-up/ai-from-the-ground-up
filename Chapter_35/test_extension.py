# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 35.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from extension_project import sample, apparent_frequency, alias_frequency
## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: alias.
    def test_alias(self):
        self.assertEqual(alias_frequency(9, 10), 1)
        self.assertEqual(alias_frequency(9, 40), 9)
    ## @brief Test: estimates.
    def test_estimates(self):
        self.assertAlmostEqual(apparent_frequency(sample(9, 10), 10), 1.0, delta=0.15)
        self.assertAlmostEqual(apparent_frequency(sample(9, 40), 40), 9.0, delta=0.15)
if __name__ == "__main__": unittest.main()
