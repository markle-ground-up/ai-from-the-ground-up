# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 30.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from attention_project import *
## @brief Unit tests for attention_project.py.
class Tests(unittest.TestCase):
    ## @brief Test: mask.
    def test_mask(self):
        a,z=attention(X,X,X,True);self.assertTrue(np.allclose(a.sum(1),1));self.assertTrue(np.allclose(np.triu(a,1),0))
    ## @brief Test: output.
    def test_output(self):
        a,z=attention(X,X,X);self.assertTrue(np.allclose(z,a@X));self.assertAlmostEqual(a[0,0],.401112,places=5)
