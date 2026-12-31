# SPDX-License-Identifier: MIT
## @file extension_project.py
# @brief AI from the Ground Up - Chapter 47.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 47 extension: will the accumulator overflow? Worst-case range for int8 inputs and weights."""
## @brief Calculate the accumulator range for int8 inputs.
#  @param weights  Integer weights.
#  @param bias     Integer bias.
#  @param lo       Smallest input.
#  @param hi       Largest input.
#  @return Tuple (minimum, maximum).
def acc_range(weights, bias, lo=-128, hi=127):
    mx = sum(w * (hi if w > 0 else lo) for w in weights) + bias
    mn = sum(w * (lo if w > 0 else hi) for w in weights) + bias
    return mn, mx

## @brief Find the smallest integer type that holds a range.
#  @param mn  Minimum.
#  @param mx  Maximum.
#  @return Type name.
def smallest_type(mn, mx):
    for name, bits in (("int8", 8), ("int16", 16), ("int32", 32)):
        if -(2 ** (bits - 1)) <= mn and mx <= 2 ** (bits - 1) - 1:
            return name
    return "wider than int32"

if __name__ == "__main__":
    cases = [("Chapter 47 rule", [12, -4], -32),
             ("64 inputs, all weights 127", [127] * 64, 0),
             ("64 inputs, weights -128", [-128] * 64, 0)]
    print("model min max smallest_type")
    for name, w, b in cases:
        mn, mx = acc_range(w, b)
        print(f"{name} | {mn} | {mx} | {smallest_type(mn, mx)}")
