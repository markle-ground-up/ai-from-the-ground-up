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
        # Held-out loss is worse than in-sample loss: training fit is optimistic.
        self.assertLess(nll(TRAIN,p),nll(TEST,p))
    ## @brief Test: the test set is genuinely held out.
    def test_held_out(self):
        self.assertTrue(set(TEST).isdisjoint(TRAIN))
        # The unseen word "voltage" must map to <unk>, not leak into the vocabulary.
        self.assertNotIn("voltage",I)
        self.assertIn((I["reads"],I["<unk>"]),list(pairs(TEST)))
