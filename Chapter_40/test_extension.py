# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 40.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from extension_project import RISKS
## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: controls do not raise.
    def test_controls_do_not_raise(self):
        self.assertTrue(all(l2 <= l for _, l, _, _, l2 in RISKS))
    ## @brief Test: totals.
    def test_totals(self):
        self.assertEqual(sum(l * i for _, l, i, _, _ in RISKS), 21)
        self.assertEqual(sum(l2 * i for _, _, i, _, l2 in RISKS), 12)
if __name__ == "__main__": unittest.main()
