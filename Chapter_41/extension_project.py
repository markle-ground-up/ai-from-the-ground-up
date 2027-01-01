# SPDX-License-Identifier: MIT
## @file extension_project.py
# @brief AI from the Ground Up - Chapter 41.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 41 extension: the same detector at different event rates (sensitivity 0.90, specificity 0.95)."""
## @brief Calculate detections and precision for a given event rate.
#  @param prevalence   Fraction of events.
#  @param sensitivity  True-positive rate.
#  @param specificity  True-negative rate.
#  @param n            Population size.
#  @return Tuple (events, true positives, false positives, precision).
#  @throws ValueError for rates outside [0, 1], a non-positive population,
#          or a scenario with no alerts (precision undefined). Without this
#          guard an invalid prevalence silently gave precision above 1.
def rates(prevalence, sensitivity=0.90, specificity=0.95, n=10000):
    for name, value in (("prevalence", prevalence), ("sensitivity", sensitivity),
                        ("specificity", specificity)):
        if not 0 <= value <= 1:
            raise ValueError(name + " must be between 0 and 1")
    if n <= 0:
        raise ValueError("n must be positive")
    events = round(n * prevalence); normal = n - events
    tp = round(sensitivity * events); fp = round((1 - specificity) * normal)
    if tp + fp == 0:
        raise ValueError("precision is undefined when there are no alerts")
    return events, tp, fp, tp / (tp + fp)

if __name__ == "__main__":
    print("prevalence events TP FP precision alerts_per_true_event")
    for p in (0.001, 0.01, 0.05, 0.20, 0.50):
        e, tp, fp, prec = rates(p)
        print(f"{p:.3f} {e} {tp} {fp} {prec:.3f} {(tp+fp)/tp:.1f}")
