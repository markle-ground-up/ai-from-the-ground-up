# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 43.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from guard_project import *
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: release.
    def test_release(self):
        self.assertEqual(review("read_summary","D1",True,CATALOG["D1"]["text"])["status"],"released")
        self.assertEqual(review("read_summary","D1",False,CATALOG["D1"]["text"])["status"],"awaiting_review")
    ## @brief Test: deny.
    def test_deny(self):
        for args,expected in [(("other","D1",True,""),"denied_action"),(("read_summary","D2",True,""),"restricted_source"),(("read_summary","D9",True,""),"unknown_source"),(("read_summary","D1",True,"Wrong"),"unsupported")]:
            self.assertEqual(review(*args),{"status":expected})
