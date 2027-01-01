# SPDX-License-Identifier: MIT
## @file extension_further.py
# @brief AI from the Ground Up - Chapter 40.
# @author Brian A. Markle
# @date 1 January 2027
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 40, Investigate further (added 1 January 2027): rate impact as well as likelihood.

A worked answer to the "Investigate further" prompt in Section 40.5. The
book's extension_project.py lowers only likelihood and prints totals as a
ranking aid; this version also lets a control lower impact.

Likelihood and impact are ordinal teaching ratings (1-3), not measured
probabilities or losses. Ordinal scores are therefore never summed into a
"total risk": this program reports how many risks fall in each band and
the highest residual priority. Controls may reduce likelihood, impact, or
both -- a recovery procedure, for example, mainly reduces impact.
Fictional data only; no real system is touched.
"""
from risk_project import priority

# asset, likelihood, impact, control, likelihood after, impact after
RISKS = [
    ("Measurement records", 3, 3, "Return only summary fields", 2, 2),
    ("Model artifact", 2, 3, "Check version before loading", 1, 3),
    ("Local summary", 2, 2, "Documented restart procedure", 2, 1),
    ("Demo display", 1, 2, "None proposed", 1, 2)]

## @brief Band name for an ordinal priority (teaching bands, not calibrated).
def band(score):
    return "high" if score >= 6 else "medium" if score >= 3 else "low"

## @brief Count risks per band for (likelihood, impact) pairs.
def band_counts(pairs):
    counts = {"high": 0, "medium": 0, "low": 0}
    for likelihood, impact in pairs:
        counts[band(priority(likelihood, impact))] += 1
    return counts

if __name__ == "__main__":
    print("asset before after control")
    for asset, l, i, control, l2, i2 in sorted(
            RISKS, key=lambda r: (-priority(r[1], r[2]), r[0])):
        print(f"{asset} | {priority(l, i)} | {priority(l2, i2)} | {control}")
    before = band_counts([(l, i) for _, l, i, _, _, _ in RISKS])
    after = band_counts([(l2, i2) for _, _, _, _, l2, i2 in RISKS])
    print("bands_before", before)
    print("bands_after", after)
    print("highest_residual", max(priority(l2, i2) for _, _, _, _, l2, i2 in RISKS))
    print("note: ordinal scores are not summed; there is no total risk number")
