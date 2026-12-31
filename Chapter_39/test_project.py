# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 39.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from privacy_project import *
R={"device":"DEMO-01","temperature_c":22,"sample_count":4,"fault_code":"NONE","operator":"FICTIONAL","location_note":"PRIVATE-DEMO"}
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: minimization.
    def test_minimization(self):
        self.assertEqual(set(request("reader","summary",R)["data"]),{"device","temperature_c","sample_count"})
        self.assertNotIn("operator",request("maintainer","diagnostic",R)["data"])
    ## @brief Test: permissions.
    def test_permissions(self):
        self.assertEqual(request("reader","diagnostic",R),{"status":"denied"})
        self.assertEqual(request("unknown","summary",R),{"status":"denied"})
