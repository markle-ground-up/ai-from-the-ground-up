# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 36.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest, random
from extension_project import summarize, remote_latency
## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: summary.
    def test_summary(self):
        s = summarize([10, 20, 30, 40, 100], 35)
        self.assertEqual(s["median"], 30); self.assertEqual(s["p95"], 100); self.assertAlmostEqual(s["met"], 0.6)
    ## @brief Test: floor.
    def test_floor(self):
        rng = random.Random(1)
        self.assertTrue(all(remote_latency(rng) >= 57 for _ in range(100)))
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        for bad in ([],[1,float('nan')],[-1]):
            with self.assertRaises(ValueError): summarize(bad,100)
        for bad in ((['a'],100),([1],float('inf')),([1],float('nan')),([10**400],100),([1],-1)):
            with self.assertRaises(ValueError): summarize(*bad)
if __name__ == "__main__": unittest.main()
