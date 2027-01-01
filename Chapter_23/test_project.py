# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 23.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
from neuron_project import X,perceptron,sigmoid,softmax
## @brief Unit tests for neuron_project.py.
class TestNeuron(unittest.TestCase):
    ## @brief Test: perceptron.
    def test_perceptron(self):
        for y in ([0,0,0,1],[0,1,1,1]):
            w,b,h=perceptron(y);np.testing.assert_array_equal(X@w+b>=0,y)
        w,b,h=perceptron([0,1,1,0]);self.assertFalse(np.array_equal(X@w+b>=0,[0,1,1,0]))
    ## @brief Test: activations.
    def test_activations(self):
        self.assertAlmostEqual(float(sigmoid(0)),.5)
        np.testing.assert_allclose(softmax([1002,1001,1000]),softmax([2,1,0]))
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        for bad in ([],[float('inf'),0]):
            with self.assertRaises(ValueError): softmax(bad)
        with self.assertRaises(ValueError): perceptron([0,1])
        with self.assertRaises(ValueError): perceptron([0,1,1,1],eta=0)
