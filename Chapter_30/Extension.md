# Chapter 30: extension

Run the reproducible extension (hand-set, untrained matrices; no live model):

    python extension_project.py
    python -m unittest test_extension -v

Compare with `reference_extension_run.txt`. It implements single-head
scaled dot-product attention with distinct projection matrices
Q = X@Wq, K = X@Wk, V = X@Wv (X is 3x4, projections 4x4), sinusoidal
positional encoding, and a minimal block (residual + layer norm around
attention, then around a 4 -> 8 -> 4 feed-forward network).

Explain, using its printed check: why is self-attention without
positional information permutation-equivariant (swapping input rows only
swaps output rows, so order is invisible), and how does adding positions
break that? Note also that the attention weights are not symmetric when
Q != K: "A attends to B" does not imply the converse.

Scope: one head only. Multi-head splitting/concatenation, padding masks,
training, and cached decoding (query length 1, key length > 1) are not
implemented; the main program's causal mask requires aligned sequences.
