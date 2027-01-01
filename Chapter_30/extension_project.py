# SPDX-License-Identifier: MIT
## @file extension_project.py
# @brief AI from the Ground Up - Chapter 30.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.


"""Chapter 30 extension: projections, positions and a minimal Transformer block.

Single-head scaled dot-product attention with distinct learned-style
projection matrices Q=X@Wq, K=X@Wk, V=X@Wv (hand-set here, not trained),
sinusoidal positional encoding, then a minimal block: residual + layer
norm around attention, and residual + layer norm around a feed-forward
network. Shapes are small enough to verify by hand: X is 3x4 (3 tokens,
d_model=4), every projection is 4x4, the feed-forward hidden size is 8.
Fictional/hand-set numbers only; no training and no live model.
"""
import numpy as np
from attention_project import attention

X = np.array([[1., 0., 0., 0.], [0., 1., 0., 0.], [1., 1., 0., 1.]])  # 3 tokens, d_model=4
WQ = np.diag([1., 0.5, 1., 1.])
WK = np.array([[0., 1., 0., 0.], [1., 0., 0., 0.],   # swap: Q != K, weights asymmetric
               [0., 0., 1., 0.], [0., 0., 0., 1.]])
WV = np.diag([2., 1., 1., 0.5])
W1 = np.vstack([np.eye(4), np.eye(4)]).T              # feed-forward 4 -> 8
B1 = np.zeros(8)
W2 = np.vstack([0.5 * np.eye(4), 0.5 * np.eye(4)])    # 8 -> 4
B2 = np.zeros(4)

## @brief Sinusoidal positional encoding for n positions, dimension d.
#  PE(pos, 2i) = sin(pos / 10000^(2i/d)); PE(pos, 2i+1) = cos(...).
#  Position 0 is [0, 1, 0, 1, ...] for any d -- checkable by hand.
def positional_encoding(n, d):
    pos = np.arange(n)[:, None]
    i = np.arange(d)[None, :]
    angle = pos / np.power(10000.0, (2 * (i // 2)) / d)
    return np.where(i % 2 == 0, np.sin(angle), np.cos(angle))

## @brief Layer norm over the feature axis (per token), no learned gain/bias.
def layer_norm(x, eps=1e-5):
    mean = x.mean(axis=1, keepdims=True)
    var = x.var(axis=1, keepdims=True)
    return (x - mean) / np.sqrt(var + eps)

## @brief Two-layer feed-forward network with ReLU: d -> hidden -> d.
def feed_forward(x):
    return np.maximum(0.0, x @ W1 + B1) @ W2 + B2

## @brief Minimal Transformer block (post-norm form, for teaching clarity).
#  Input 3x4 -> add positions -> attention sublayer (residual + norm)
#  -> feed-forward sublayer (residual + norm) -> output 3x4.
#  @return (block output, attention weights)
def transformer_block(x, causal=True, use_positions=True):
    h = x + positional_encoding(x.shape[0], x.shape[1]) if use_positions else x.copy()
    weights, attended = attention(h @ WQ, h @ WK, h @ WV, causal=causal)
    h = layer_norm(h + attended)          # residual + norm
    h = layer_norm(h + feed_forward(h))   # residual + norm
    return h, weights

## @brief Print shapes and hand-checkable values for the extension.
def main():
    np.set_printoptions(precision=4, suppress=True)
    print("X shape", X.shape, "Wq/Wk/Wv shape", WQ.shape)
    print("positional encoding (d=4)\n", positional_encoding(3, 4))
    q, k, v = X @ WQ, X @ WK, X @ WV
    print("Q\n", q, "\nK\n", k, "\nV\n", v)
    weights, _ = attention(q, k, v, causal=True)
    print("causal attention weights (note: not symmetric, Q != K)\n", weights)
    out, _ = transformer_block(X)
    print("block output shape", out.shape, "\n", out)
    # Without positions, self-attention is permutation-equivariant: swapping
    # input rows only swaps output rows, so word order is invisible.
    perm = [1, 0, 2]
    plain, _ = transformer_block(X, causal=False, use_positions=False)
    plain_perm, _ = transformer_block(X[perm], causal=False, use_positions=False)
    print("permutation-equivariant without positions:",
          bool(np.allclose(plain_perm, plain[perm])))
    positioned, _ = transformer_block(X, causal=False, use_positions=True)
    positioned_perm, _ = transformer_block(X[perm], causal=False, use_positions=True)
    print("permutation-equivariant with positions:",
          bool(np.allclose(positioned_perm, positioned[perm])))

if __name__ == "__main__":
    main()
