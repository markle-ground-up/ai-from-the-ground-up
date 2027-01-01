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
    ## @brief Test: harm at both signs (exact counts; not symmetric).
    def test_harm_at_both_signs(self):
        self.assertEqual(evaluate(-3)[0], 6); self.assertEqual(evaluate(3)[0], 5)
    ## @brief Test: review band fails under larger shift (confident errors).
    def test_review_band_fails_under_large_shift(self):
        # Offset +6: every case is decided, only half correctly.
        self.assertEqual(evaluate(6), (4, 8, 4))
        self.assertEqual(evaluate(4), (4, 6, 4))
    ## @brief Test: invalid offset or inverted band is rejected.
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError): evaluate(float("nan"))
        with self.assertRaises(ValueError): evaluate(0, review=(23, 21))
if __name__ == "__main__": unittest.main()
