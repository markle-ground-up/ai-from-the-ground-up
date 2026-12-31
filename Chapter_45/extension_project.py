# SPDX-License-Identifier: MIT
## @file extension_project.py
# @brief AI from the Ground Up - Chapter 45.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 45 extension: how uncertain is a 120-example test accuracy? Seeded bootstrap of the Chapter 45 results."""
import random
CORRECT, TOTAL = 99, 120   # 48 + 51 correct out of 120 (Chapter 45 confusion matrix)

## @brief Estimate a 95% bootstrap interval for accuracy.
#  @param correct  Correct predictions.
#  @param total    Total predictions.
#  @param reps     Resamples.
#  @param seed     Random seed.
#  @return Tuple (lower, upper).
def bootstrap(correct, total, reps=2000, seed=45):
    rng = random.Random(seed)
    outcomes = [1] * correct + [0] * (total - correct)
    accs = sorted(sum(outcomes[int(rng.random() * total)] for _ in range(total)) / total for _ in range(reps))
    return accs[int(0.025 * reps)], accs[int(0.975 * reps) - 1]

if __name__ == "__main__":
    lo, hi = bootstrap(CORRECT, TOTAL)
    print(f"test_accuracy {CORRECT}/{TOTAL} = {CORRECT/TOTAL:.4f}")
    print(f"bootstrap_95_interval {lo:.4f} to {hi:.4f} (2000 resamples, seed 45)")
    lo2, hi2 = bootstrap(825, 1000)
    print(f"same_accuracy_n1000 {lo2:.4f} to {hi2:.4f}")
