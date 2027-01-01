# SPDX-License-Identifier: MIT
## @file extension_project.py
# @brief AI from the Ground Up - Chapter 42.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 42 extension: sweep a calibration offset, including shifts large

enough that wrong readings leave the review band and become confident
errors. Fictional teaching units; see adversarial_project.py for the
bounded-perturbation evasion and model-protection exercises.
"""
VALUES = [18, 19, 20, 21, 23, 24, 25, 26]
LABELS = [0, 0, 0, 0, 1, 1, 1, 1]

## @brief Apply a sensor offset and count decisions with and without the review band.
#  @param offset  Offset added to each value.
#  @param review  Inclusive review band (low, high).
#  @return Tuple (correct without review, decided with review, correct with review).
def evaluate(offset, review=(21, 23)):
    if type(offset) not in (int, float) or offset != offset or abs(offset) == float("inf"):
        raise ValueError("offset must be a finite number")
    if review[0] > review[1]:
        raise ValueError("review band must be (low, high) with low <= high")
    decided = correct = right_all = 0
    for v, y in zip(VALUES, LABELS):
        m = v + offset
        pred = int(m >= 22)
        right_all += pred == y
        if review[0] <= m <= review[1]:
            continue
        decided += 1; correct += pred == y
    return right_all, decided, correct

if __name__ == "__main__":
    print("offset accuracy coverage decided_accuracy")
    for off in range(-6, 7):
        r, d, c = evaluate(off)
        da = f"{c}/{d}" if d else "none"
        print(f"{off:+d} {r}/8 {d}/8 {da}")
    print("note: at large offsets coverage rises again while decided accuracy")
    print("falls -- wrong readings have left the review band (confident errors).")
    print("A review band is not drift monitoring; recalibrate when shift grows.")
