# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 29.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from token_project import *
## @brief Unit tests for token_project.py.
class Tests(unittest.TestCase):
    ## @brief Test: ids.
    def test_ids(self):
        v=vocab(CORPUS);self.assertEqual(encode("Motor.",v),[7,0])
    ## @brief Test: context.
    def test_context(self):
        v=vocab(CORPUS);C=contexts(CORPUS,v);self.assertTrue(np.array_equal(C,C.T));self.assertAlmostEqual(cosine(C[v["motor"]],C[v["pump"]]),.8)
    ## @brief Test: malformed input is refused (added 1 January 2027).
    def test_input_checks_2027(self):
        import warnings
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter('always'); self.assertEqual(tokenize('café'),['caf'])
        self.assertTrue(any('ASCII' in str(x.message) for x in w))
        with self.assertRaises(ValueError): contexts(['a b'],vocab(['a b']),window=0)
        with warnings.catch_warnings():
            warnings.simplefilter('error'); self.assertEqual(tokenize('a — b'),['a','—','b'])  # kept punctuation: no warning
