# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 42.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from extension_project import evaluate
## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: reference.
    def test_reference(self): self.assertEqual(evaluate(0), (8, 6, 6))
    ## @brief Test: symmetry of harm.
    def test_symmetry_of_harm(self): self.assertLess(evaluate(-3)[0], 8); self.assertLess(evaluate(3)[0], 8)
if __name__ == "__main__": unittest.main()
