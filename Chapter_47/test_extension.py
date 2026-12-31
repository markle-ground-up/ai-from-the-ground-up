# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 47.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from extension_project import acc_range, smallest_type
## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: rule.
    def test_rule(self): self.assertEqual(acc_range([12, -4], -32), (-2076, 2004))
    ## @brief Test: types.
    def test_types(self):
        self.assertEqual(smallest_type(-2076, 2004), "int16")
        self.assertEqual(smallest_type(*acc_range([127] * 64, 0)), "int32")
if __name__ == "__main__": unittest.main()
