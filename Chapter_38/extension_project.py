# SPDX-License-Identifier: MIT
## @file extension_project.py
# @brief AI from the Ground Up - Chapter 38.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 38 extension: compare a new input window with the reference window (synthetic temperatures)."""
import math

REFERENCE = [20, 21, 21, 22, 22, 22, 23, 23, 24, 25]
NEW_WINDOW = [21, 22, 23, 23, 24, 24, 25, 26, 27, 29]
BINS = [(-math.inf, 21.5), (21.5, 23.5), (23.5, 27.5), (27.5, math.inf)]

## @brief Calculate the fraction of values in each bin.
#  @param values  Values.
#  @return List of proportions.
def proportions(values):
    counts = [sum(lo <= v < hi for v in values) for lo, hi in BINS]
    return [c / len(values) for c in counts]

EPS = 0.01  # an empty bin is given proportion 0.01 inside PSI, to avoid log(0)

## @brief Calculate the population stability index between two samples.
#  @param ref  Reference sample.
#  @param new  New sample.
#  @return PSI value.
def psi(ref, new):
    p = [max(x, EPS) for x in proportions(ref)]; q = [max(x, EPS) for x in proportions(new)]
    return sum((qi - pi) * math.log(qi / pi) for pi, qi in zip(p, q))

if __name__ == "__main__":
    mean = lambda v: sum(v) / len(v)
    print(f"reference_mean {mean(REFERENCE):.1f} new_mean {mean(NEW_WINDOW):.1f}")
    print("bin reference new")
    for (lo, hi), a, b in zip(BINS, proportions(REFERENCE), proportions(NEW_WINDOW)):
        print(f"[{lo},{hi}) {a:.2f} {b:.2f}")
    print(f"PSI {psi(REFERENCE, NEW_WINDOW):.2f}")
    print(f"PSI_same_window {psi(REFERENCE, REFERENCE):.2f}")
