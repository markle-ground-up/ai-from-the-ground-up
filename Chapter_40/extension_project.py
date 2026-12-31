# SPDX-License-Identifier: MIT
## @file extension_project.py
# @brief AI from the Ground Up - Chapter 40.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 40 extension: residual risk after proposed controls (ordinal teaching ratings)."""
RISKS = [  # asset, likelihood, impact, control, likelihood after control
    ("Measurement records", 3, 3, "Return only summary fields", 1),
    ("Model artifact", 2, 3, "Check version before loading", 1),
    ("Local summary", 2, 2, "Documented restart procedure", 2),
    ("Demo display", 1, 2, "None proposed", 1)]

if __name__ == "__main__":
    print("asset before after control")
    before = after = 0
    for asset, l, i, control, l2 in sorted(RISKS, key=lambda r: -r[1] * r[2]):
        print(f"{asset} | {l*i} | {l2*i} | {control}")
        before += l * i; after += l2 * i
    print(f"total_before {before} total_after {after}")
