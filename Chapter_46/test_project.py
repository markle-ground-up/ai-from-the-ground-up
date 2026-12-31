# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 46.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from document_project import *
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: questions.
    def test_questions(self):
        self.assertTrue(all([c["source"] for c in answer(q)]==expect for q,expect in QUESTIONS))
    ## @brief Test: grounding.
    def test_grounding(self):
        self.assertFalse(valid({"source":"D1","text":"Incorrect"}))
        self.assertEqual(answer("Unknown topic?"),[])
        self.assertTrue(all(valid(c) for c in answer("hours and return")))
