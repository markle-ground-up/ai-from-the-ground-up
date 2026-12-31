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

"""Chapter 42 extension: sweep a calibration offset and report accuracy and coverage (teaching units)."""
VALUES = [18, 19, 20, 21, 23, 24, 25, 26]
LABELS = [0, 0, 0, 0, 1, 1, 1, 1]

## @brief Apply a sensor offset and count decisions with and without the review band.
#  @param offset  Offset added to each value.
#  @param review  Inclusive review band (low, high).
#  @return Tuple (correct without review, decided with review, correct with review).
def evaluate(offset, review=(21, 23)):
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
    for off in (-3, -2, -1, 0, 1, 2, 3):
        r, d, c = evaluate(off)
        da = f"{c}/{d}" if d else "none"
        print(f"{off:+d} {r}/8 {d}/8 {da}")
