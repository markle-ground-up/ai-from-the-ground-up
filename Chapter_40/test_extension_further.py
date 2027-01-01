# SPDX-License-Identifier: MIT
## @file test_extension_further.py
# @brief AI from the Ground Up - Chapter 40.
# @author Brian A. Markle
# @date 1 January 2027
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from extension_further import RISKS, band_counts
## @brief Unit tests for extension_further.py.
class T(unittest.TestCase):
    ## @brief Test: controls do not raise likelihood or impact.
    def test_controls_do_not_raise_risk(self):
        self.assertTrue(all(l2 <= l and i2 <= i for _, l, i, _, l2, i2 in RISKS))
    ## @brief Test: band counts instead of summed ordinal scores.
    def test_band_counts_not_totals(self):
        self.assertEqual(band_counts([(l, i) for _, l, i, _, _, _ in RISKS]),
                         {"high": 2, "medium": 1, "low": 1})
        self.assertEqual(band_counts([(l2, i2) for _, _, _, _, l2, i2 in RISKS]),
                         {"high": 0, "medium": 2, "low": 2})
    ## @brief Test: a recovery control can act on impact alone.
    def test_recovery_control_reduces_impact(self):
        local = [r for r in RISKS if r[0] == "Local summary"][0]
        self.assertEqual((local[1], local[2], local[4], local[5]), (2, 2, 2, 1))
if __name__ == "__main__": unittest.main()
