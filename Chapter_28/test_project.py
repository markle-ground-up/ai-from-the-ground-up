# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 28.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from grid_project import step,train,greedy,GOAL,WALLS
## @brief Unit tests for grid_project.py.
class Tests(unittest.TestCase):
    ## @brief Test: environment.
    def test_environment(self):
        self.assertEqual(step(0,0),(0,-.04,False))
        self.assertEqual(step(1,2),(1,-.04,False))
        self.assertEqual(step(11,2),(15,1.,True))
    ## @brief Test: route.
    def test_route(self):
        Q,r=train();route,reward=greedy(Q)
        self.assertEqual(route[-1],GOAL);self.assertEqual(len(route)-1,6)
        self.assertFalse(set(route)&WALLS);self.assertAlmostEqual(reward,.8)
        self.assertGreater(r[-100:].mean(),r[:100].mean())
    ## @brief Test: malformed input is refused (added 1 January 2027).
    def test_input_checks_2027(self):
        for s,a in ((next(iter(WALLS)),0),(0,-1),(0,4),(16,0)):
            with self.assertRaises(ValueError): step(s,a)
