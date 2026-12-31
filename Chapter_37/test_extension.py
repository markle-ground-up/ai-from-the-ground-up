# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 37.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from extension_project import q, int_class, float_class, agreement
## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: codes.
    def test_codes(self):
        self.assertEqual(q(0.5, 0.0625), 8); self.assertEqual(q(-0.25, 0.0625), -4); self.assertEqual(q(100, 0.0625), 127)
    ## @brief Test: book cases.
    def test_book_cases(self):
        self.assertEqual(int_class(0.5, 0.25, 0.0625), 1); self.assertEqual(int_class(0.16, 0.0, 0.0625), 1)
        self.assertEqual(float_class(0.16, 0.0), 0)
    ## @brief Test: finer scale agrees more.
    def test_finer_scale_agrees_more(self):
        self.assertGreater(agreement(0.015625)[0], agreement(0.25)[0])
if __name__ == "__main__": unittest.main()
