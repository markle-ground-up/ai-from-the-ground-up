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
    ## @brief Test: development questions (authored with the documents).
    def test_questions(self):
        self.assertTrue(all([c["source"] for c in answer(q)]==expect for q,expect in QUESTIONS))
    ## @brief Test: grounding accepts paraphrase, rejects invention and irrelevance.
    def test_grounding(self):
        # A correct paraphrase is supported even though it is not an exact quote.
        paraphrase={"source":"D1","text":"The lab opens at 9 am."}
        self.assertTrue(valid(paraphrase,"What are the hours?"))
        self.assertFalse(exact_quote(paraphrase))
        self.assertTrue(valid({"source":"D3","text":
            "You must bring equipment back within seven days."},"What is the return rule?"))
        # Invented or altered facts fail, including a changed number.
        self.assertFalse(valid({"source":"D1","text":"Incorrect"}))
        self.assertFalse(valid({"source":"D1","text":"The lab opens at 8 am."},
                               "What are the hours?"))
        self.assertFalse(valid({"source":"D3","text":
            "Return equipment to the desk within nine days."},"What is the return rule?"))
        self.assertFalse(valid({"source":"D9","text":"The lab opens at 9 am."}))
        # An exact quote that does not address the question is not support.
        quote={"source":"D1","text":DOCS["D1"][1]}
        self.assertTrue(exact_quote(quote))
        self.assertFalse(valid(quote,"How does booking work?"))
        self.assertEqual(answer("Unknown topic?"),[])
        self.assertTrue(all(valid(c,"hours and return") for c in answer("hours and return")))
    ## @brief Test: held-out set is separate and the baseline honestly fails it.
    def test_held_out(self):
        self.assertTrue({q for q,_ in HELD_OUT}.isdisjoint(q for q,_ in QUESTIONS))
        result=evaluate(HELD_OUT)
        self.assertEqual((result["correct"],result["total"]),(5,8))
        self.assertEqual((result["supported"],result["claims"]),(6,6))
        self.assertFalse(result["passed"])  # below the 6/8 pass criterion
    ## @brief Test: the evaluation itself can fail a bad system.
    def test_evaluation_can_fail(self):
        # A system that always cites D1 with an invented opening time fails
        # both the correctness and the supported-claims parts of the criterion.
        bad=lambda q:[{"source":"D1","text":"The lab opens at 8 am."}]
        result=evaluate(HELD_OUT,bad)
        self.assertFalse(result["passed"])
        self.assertLess(result["supported"],result["claims"])
        # A system that always abstains also fails: abstention is not a free pass.
        self.assertFalse(evaluate(HELD_OUT,lambda q:[])["passed"])
