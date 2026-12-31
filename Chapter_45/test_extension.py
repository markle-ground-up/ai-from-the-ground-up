# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 45.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from extension_project import bootstrap
## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: interval contains estimate.
    def test_interval_contains_estimate(self):
        lo, hi = bootstrap(99, 120); self.assertLess(lo, 0.825); self.assertGreater(hi, 0.825)
    ## @brief Test: larger sample narrower.
    def test_larger_sample_narrower(self):
        a, b = bootstrap(99, 120); c, d = bootstrap(825, 1000); self.assertLess(d - c, b - a)
if __name__ == "__main__": unittest.main()
