# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 48.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from security_project import *
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: policy.
    def test_policy(self):
        self.assertTrue(all((request(r,a) is not None)==expected for r,a,expected in CASES))
    ## @brief Test: minimize.
    def test_minimize(self):
        self.assertEqual(set(request("viewer","summary")),{"device","sample_count"})
        self.assertNotIn("private_note",request("maintainer","diagnostic"))
