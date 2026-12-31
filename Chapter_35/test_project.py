# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 35.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from iot_project import *
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: windows.
    def test_windows(self):
        a,b=aggregate(READINGS)
        self.assertAlmostEqual(a['mean_c'],64/3)
        self.assertEqual((a['valid'],b['valid'],b['start_s'],b['mean_c']),(3,4,8,23.5))
    ## @brief Test: missing and routing.
    def test_missing_and_routing(self):
        self.assertIsNone(aggregate([None])[0]['mean_c'])
        r=LocalRouter();a=[];r.subscribe("a",a.append);r.publish("b",{"v":1});self.assertEqual(a,[])
        r.publish("a",{"v":2});self.assertEqual(a,[{"v":2}])
