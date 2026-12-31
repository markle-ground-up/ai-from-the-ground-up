# SPDX-License-Identifier: MIT
## @file extension_project.py
# @brief AI from the Ground Up - Chapter 37.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 37 extension: how often does int8 quantization change the decision? (grid of synthetic inputs)"""
from decimal import Decimal, ROUND_HALF_UP

## @brief Quantize a value to a signed 8-bit code.
#  @param x  Value.
#  @param s  Scale.
#  @return Code clipped to -128..127.
def q(x, s):
    v = int((Decimal(str(x)) / Decimal(str(s))).to_integral_value(rounding=ROUND_HALF_UP))
    return max(-128, min(127, v))

## @brief Classify with the floating-point rule.
#  @param x1  First input.
#  @param x2  Second input.
#  @return 0 or 1.
def float_class(x1, x2):
    return int(0.75 * x1 - 0.25 * x2 - 0.125 >= 0)

## @brief Classify with the quantized integer rule.
#  @param x1  First input.
#  @param x2  Second input.
#  @param s   Scale.
#  @return 0 or 1.
def int_class(x1, x2, s):
    w1, w2 = q(0.75, s), q(-0.25, s)
    bias = round(-0.125 / (s * s))
    return int(q(x1, s) * w1 + q(x2, s) * w2 + bias >= 0)

## @brief Count grid inputs where the integer rule agrees with the floating-point rule.
#  @param s      Scale.
#  @param steps  Grid steps per axis.
#  @return Tuple (agreeing points, total points).
def agreement(s, steps=100):
    pts = [i / steps for i in range(steps + 1)]
    same = sum(float_class(a, b) == int_class(a, b, s) for a in pts for b in pts)
    return same, len(pts) ** 2

if __name__ == "__main__":
    print("scale grid_points agree disagree agreement")
    for s in (0.25, 0.0625, 0.015625):
        same, total = agreement(s)
        print(f"{s} {total} {same} {total-same} {100*same/total:.2f}%")
