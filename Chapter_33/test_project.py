# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 33.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from retrieval_project import *
## @brief Unit tests for retrieval_project.py.
class Tests(unittest.TestCase):
    ## @brief Test: retrieval.
    def test_retrieval(self):
        self.assertEqual(answer(QUESTIONS[1][0])[0],"D2");self.assertEqual(answer(QUESTIONS[5][0])[0],None)
    ## @brief Test: abstain.
    def test_abstain(self):
        self.assertEqual(answer("Parking fee")[0],None);self.assertEqual(sum(answer(q)[0]==d for q,d in QUESTIONS),5)
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        for bad in (0,-1,True,1.5):
            with self.assertRaises(ValueError): retrieve('pump',k=bad)
