# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 36.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from edge_project import *
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: traffic.
    def test_traffic(self):
        self.assertEqual(traffic(10,20,16),11520000)
        self.assertEqual(traffic(10,1,40),1440000)
    ## @brief Test: latency.
    def test_latency(self):
        self.assertEqual(latency([5,8,2]),15)
        self.assertEqual(latency([5,30,20,30,2]),87)
        with self.assertRaises(ValueError):latency([-1])
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        with self.assertRaises(ValueError): latency([])
        with self.assertRaises(ValueError): traffic(2.5,True,20,16)
        for bad in ((2.5,1,20,16),(float('inf'),1,20,16)):
            with self.assertRaises(ValueError): traffic(*bad)
        with self.assertRaises(ValueError): latency([float('nan')])
        self.assertEqual(latency([10**400]),10**400)  # huge ints are finite, no OverflowError
        self.assertEqual(traffic(10**400,1,1,1),10**400)
