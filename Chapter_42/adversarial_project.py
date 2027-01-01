# SPDX-License-Identifier: MIT
## @file adversarial_project.py
# @brief AI from the Ground Up - Chapter 42.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.


"""Toy evasion and model-protection exercises (defensive, fictional).

Evasion here means: on your own toy classifier, how large a bounded
perturbation is needed to flip a prediction? That measures robustness;
it is not a tool for attacking anyone else's system, and no real model,
data, or network is involved. Environmental shift (robustness_project.py)
is different: an adversary chooses the worst input inside a budget,
rather than applying a prespecified offset.

Model protection is practised as artifact checksum verification plus
access control and a query rate limit -- the controls that limit who can
use or replace a model and how often it can be probed.
"""
import hashlib
import math
import hmac

# Toy linear classifier on two fictional features, hand-checkable:
# score = 0.6*x1 + 0.8*x2 - 1.0; predict 1 when score >= 0.
WEIGHTS = (0.6, 0.8)
BIAS = -1.0
POINTS = [((1.0, 1.0), 1), ((0.5, 0.5), 0), ((2.0, 0.0), 1), ((0.0, 0.5), 0)]

## @brief Toy classifier prediction for a fictional point.
def predict(point):
    return int(WEIGHTS[0] * point[0] + WEIGHTS[1] * point[1] + BIAS >= 0)

## @brief Worst-case bounded perturbation against the toy classifier.
#  Each feature may move by at most budget (L-infinity budget). The
#  white-box worst case moves each feature against its weight's sign,
#  which is exactly why knowing the weights matters to an attacker --
#  and why access control and rate limits below matter to a defender.
def evade(point, budget):
    if not (isinstance(budget, (int, float)) and not isinstance(budget, bool)
            and math.isfinite(budget) and budget >= 0):  # input check added 1 January 2027
        raise ValueError("budget must be a finite, non-negative number")
    if len(point) != len(WEIGHTS):
        raise ValueError(f"point must have {len(WEIGHTS)} features")
    direction = -1 if predict(point) == 1 else 1
    return tuple(x + direction * budget * (1 if w > 0 else -1)
                 for x, w in zip(point, WEIGHTS))

## @brief Fraction of fictional points flipped at each perturbation budget.
def flip_rate(budget):
    flips = sum(predict(evade(point, budget)) != label
                for point, label in POINTS if predict(point) == label)
    return flips, len(POINTS)

# --- Model protection: checksum, access control, rate limit ---
ARTIFACT = b"fictional toy model weights v1: 0.6 0.8 -1.0"

## @brief SHA-256 checksum (hex) of a model artifact's bytes.
def checksum(data):
    return hashlib.sha256(data).hexdigest()

## @brief Verify an artifact against its expected checksum (constant-time).
def verify_artifact(data, expected_hex):
    return hmac.compare_digest(checksum(data), expected_hex)

## @brief Access-controlled, rate-limited query gate for the toy model.
class ModelGate:
    ## @brief Roles allowed to query, and queries allowed per fictional window.
    def __init__(self, allowed_roles=("analyst",), max_queries=3):
        self.allowed_roles = set(allowed_roles)
        self.max_queries = max_queries
        self.used = {}
    ## @brief Query the toy model if the principal's role and budget allow it.
    #  @return Prediction, or None when denied (role or rate limit).
    def query(self, principal, role, point):
        if role not in self.allowed_roles:
            return None
        if self.used.get(principal, 0) >= self.max_queries:
            return None  # rate limit: bounds probing/extraction attempts
        self.used[principal] = self.used.get(principal, 0) + 1
        return predict(point)

## @brief Print evasion success vs budget and the protection checks.
def main():
    print("budget flipped of", len(POINTS), "fictional points (own toy classifier)")
    for budget in (0.0, 0.1, 0.25, 0.5, 1.0):
        flips, total = flip_rate(budget)
        print(f"{budget:.2f} {flips}/{total}")
    print("larger budget flips more points: robustness is a budget statement,")
    print("not a yes/no property. Defences: train/validate under perturbation,")
    print("restrict inputs, monitor drift, and protect the model itself:")
    expected = checksum(ARTIFACT)
    print("artifact checksum verifies:", verify_artifact(ARTIFACT, expected))
    print("tampered artifact verifies:", verify_artifact(ARTIFACT + b" ", expected))
    gate = ModelGate()
    print("analyst queries:", [gate.query("ana", "analyst", POINTS[0][0]) for _ in range(4)])
    print("guest query:", gate.query("gus", "guest", POINTS[0][0]))

if __name__ == "__main__":
    main()
