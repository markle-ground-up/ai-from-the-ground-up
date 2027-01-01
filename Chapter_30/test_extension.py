# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 30.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.


import unittest
import numpy as np
from extension_project import (X, WQ, WK, WV, positional_encoding,
                               layer_norm, feed_forward, transformer_block)
from attention_project import attention

## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: projection and block shapes are hand-verifiable.
    def test_shapes(self):
        self.assertEqual((X @ WQ).shape, (3, 4))
        self.assertEqual((X @ WK).shape, (3, 4))
        self.assertEqual((X @ WV).shape, (3, 4))
        self.assertEqual(feed_forward(X).shape, (3, 4))
        out, weights = transformer_block(X)
        self.assertEqual(out.shape, (3, 4))
        self.assertEqual(weights.shape, (3, 3))
    ## @brief Test: positional encoding values are hand-checkable.
    def test_positional_encoding(self):
        pe = positional_encoding(3, 4)
        self.assertTrue(np.allclose(pe[0], [0.0, 1.0, 0.0, 1.0]))
        self.assertTrue(np.allclose(pe[1], [np.sin(1), np.cos(1),
                                            np.sin(0.01), np.cos(0.01)]))
    ## @brief Test: causal mask, row sums, and asymmetric weights (Q != K).
    def test_mask_and_asymmetry(self):
        weights, _ = attention(X @ WQ, X @ WK, X @ WV, causal=True)
        self.assertTrue(np.allclose(np.triu(weights, 1), 0))
        self.assertTrue(np.allclose(weights.sum(1), 1))
        unmasked, _ = attention(X @ WQ, X @ WK, X @ WV)
        self.assertFalse(np.allclose(unmasked, unmasked.T))
    ## @brief Test: positions break permutation equivariance; without, not.
    def test_positions_break_permutation_equivariance(self):
        perm = [1, 0, 2]
        plain, _ = transformer_block(X, causal=False, use_positions=False)
        plain_perm, _ = transformer_block(X[perm], causal=False, use_positions=False)
        self.assertTrue(np.allclose(plain_perm, plain[perm]))
        positioned, _ = transformer_block(X, causal=False, use_positions=True)
        positioned_perm, _ = transformer_block(X[perm], causal=False, use_positions=True)
        self.assertFalse(np.allclose(positioned_perm, positioned[perm]))
    ## @brief Test: layer norm gives zero mean / unit variance per token.
    def test_layer_norm(self):
        normed = layer_norm(np.array([[1., 3., 2., 4.], [2., 2., 2., 3.]]))
        self.assertTrue(np.allclose(normed.mean(1), 0, atol=1e-6))
        self.assertAlmostEqual(normed[0].var(), 1.0, places=4)
if __name__ == "__main__":
    unittest.main()
