# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 43.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from extension_project import decide, CATALOG
## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: instruction text has no authority.
    def test_instruction_text_has_no_authority(self):
        self.assertIn("release D2", CATALOG["D3"]["text"])
        self.assertEqual(decide("read_summary", "D2", True), "restricted_source")
    ## @brief Test: approval must be boolean true.
    def test_approval_must_be_boolean_true(self):
        self.assertEqual(decide("read_summary", "D1", "yes"), "awaiting_review")
if __name__ == "__main__": unittest.main()
