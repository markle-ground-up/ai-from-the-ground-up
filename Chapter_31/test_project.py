# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 31.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from language_project import *
## @brief Unit tests for language_project.py.
class Tests(unittest.TestCase):
    ## @brief Test: distribution.
    def test_distribution(self):
        p,u=fit(TRAIN);self.assertTrue(np.allclose(p.sum(1),1));self.assertTrue(np.all(p[:,I["<bos>"]]==0))
    ## @brief Test: loss.
    def test_loss(self):
        p,u=fit(TRAIN);self.assertLess(nll(TEST,p),nll(TEST,u));self.assertEqual(len(list(pairs(TEST))),12)
    ## @brief Test: the added held-out sentences are genuinely held out (added 1 January 2027).
    def test_held_out(self):
        p,u=fit(TRAIN)
        self.assertTrue(set(HELD_OUT).isdisjoint(TRAIN))
        self.assertNotIn("voltage",I)                      # the unseen word maps to <unk>
        self.assertIn((I["reads"],I["<unk>"]),list(pairs(HELD_OUT)))
        self.assertLess(nll(HELD_OUT,p),nll(HELD_OUT,u))   # bigram still beats unigram
        self.assertLess(nll(TEST,p),nll(HELD_OUT,p))       # familiar text scores better than unseen text
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        for bad in (0,-0.1):
            with self.assertRaises(ValueError): fit(TRAIN,alpha=bad)
