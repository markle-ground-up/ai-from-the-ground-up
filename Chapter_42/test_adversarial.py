# SPDX-License-Identifier: MIT
## @file test_adversarial.py
# @brief AI from the Ground Up - Chapter 42.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.


import unittest
from adversarial_project import (POINTS, predict, evade, flip_rate,
                                 ARTIFACT, checksum, verify_artifact, ModelGate)

## @brief Unit tests for adversarial_project.py (own toy model, fictional data).
class T(unittest.TestCase):
    ## @brief Test: toy classifier is correct before any perturbation.
    def test_clean_points(self):
        self.assertTrue(all(predict(p) == y for p, y in POINTS))
        self.assertEqual(flip_rate(0.0), (0, 4))
    ## @brief Test: flip success grows with the perturbation budget.
    def test_evasion_vs_budget(self):
        self.assertEqual(flip_rate(0.1), (0, 4))  # score moves 1.4*budget; smallest margin is 0.2
        self.assertEqual(flip_rate(0.25), (2, 4))
        self.assertEqual(flip_rate(1.0), (4, 4))
        rates = [flip_rate(b)[0] for b in (0.0, 0.1, 0.25, 0.5, 1.0)]
        self.assertEqual(rates, sorted(rates))
        with self.assertRaises(ValueError): evade(POINTS[0][0], -0.1)
    ## @brief Test: checksum catches a tampered artifact.
    def test_artifact_checksum(self):
        self.assertTrue(verify_artifact(ARTIFACT, checksum(ARTIFACT)))
        self.assertFalse(verify_artifact(ARTIFACT + b"x", checksum(ARTIFACT)))
    ## @brief Test: role check and rate limit bound model queries.
    def test_access_control_and_rate_limit(self):
        gate = ModelGate(max_queries=3)
        self.assertEqual([gate.query("ana", "analyst", POINTS[0][0]) for _ in range(4)],
                         [1, 1, 1, None])
        self.assertIsNone(gate.query("gus", "guest", POINTS[0][0]))
        # A different analyst has a separate budget.
        self.assertEqual(gate.query("ben", "analyst", POINTS[0][0]), 1)
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        with self.assertRaises(ValueError): evade(POINTS[0][0], float('nan'))
        with self.assertRaises(ValueError): evade((1.0,), 0.5)
if __name__ == "__main__":
    unittest.main()
