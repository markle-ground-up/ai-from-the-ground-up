# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 46.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from extension_project import at_k
## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: example.
    def test_example(self):
        self.assertEqual(at_k(["D1", "D2", "D3"], {"D1", "D3"}, 2), (0.5, 0.5))
        self.assertEqual(at_k(["D2", "D3"], {"D3"}, 1), (0.0, 0.0))
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        for bad in ((['a'],{'a'},0),(['a'],set(),1)):
            with self.assertRaises(ValueError): at_k(*bad)
if __name__ == "__main__": unittest.main()
