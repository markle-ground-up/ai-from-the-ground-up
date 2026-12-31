# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 39.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from extension_project import ROWS, k_anonymity, band
## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: exact unique.
    def test_exact_unique(self): self.assertEqual(k_anonymity(ROWS, lambda r: r), 1)
    ## @brief Test: band.
    def test_band(self): self.assertEqual(band(9), "0-9"); self.assertEqual(band(10), "10+")
    ## @brief Test: coarse.
    def test_coarse(self): self.assertGreaterEqual(k_anonymity(ROWS, lambda r: (r[1], band(r[2]))), 3)
if __name__ == "__main__": unittest.main()
