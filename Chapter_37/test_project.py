# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 37.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from tiny_project import *
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: quantization.
    def test_quantization(self):
        self.assertEqual([quantize(x,SCALE) for x in (0.5,-0.5,100,-100)],[8,-8,127,-128])
    ## @brief Test: inference.
    def test_inference(self):
        self.assertEqual(integer(CASES[0]),(48,0.1875))
        self.assertEqual(integer(CASES[1]),(-40,-0.15625))
        self.assertEqual(sum((floating(x)>=0)==(integer(x)[1]>=0) for x in CASES),4)
