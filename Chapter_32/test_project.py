# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 32.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from prompt_project import *
## @brief Unit tests for prompt_project.py.
class Tests(unittest.TestCase):
    ## @brief Test: fixture.
    def test_fixture(self):
        self.assertEqual(sum(all(score(c["structured"],c)) for c in CASES),4)
    ## @brief Test: failures.
    def test_failures(self):
        for bad in ("hello","[]","{\"status\":\"wrong\",\"source\":\"A\"}"): self.assertEqual(score(bad,CASES[0]),(False,False,False))
        self.assertEqual(score('{"status":"within","source":"X"}',CASES[0]),(True,True,False))
