# SPDX-License-Identifier: MIT
## @file extension_project.py
# @brief AI from the Ground Up - Chapter 39.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 39 extension: k-anonymity of an invented technician table before and after generalization."""
from collections import Counter

ROWS = [  # (site, shift, years_experience) -- all invented
    ("North", "day", 3), ("North", "day", 4), ("North", "night", 12), ("North", "night", 14),
    ("South", "day", 2), ("South", "day", 7), ("South", "night", 11), ("South", "night", 13),
    ("East", "day", 5), ("East", "day", 6), ("East", "night", 15), ("East", "night", 18)]

## @brief Generalize years of service into a band.
#  @param years  Years.
#  @return "0-9" or "10+".
def band(years):
    return "0-9" if years < 10 else "10+"

## @brief Calculate k, the size of the smallest group sharing a key.
#  @param rows  Records.
#  @param key   Function giving the quasi-identifier.
#  @return Smallest group size.
def k_anonymity(rows, key):
    return min(Counter(key(r) for r in rows).values())

if __name__ == "__main__":
    exact = lambda r: (r[0], r[1], r[2])
    banded = lambda r: (r[0], r[1], band(r[2]))
    coarse = lambda r: (r[1], band(r[2]))
    for name, key in (("site+shift+years", exact), ("site+shift+band", banded), ("shift+band", coarse)):
        groups = Counter(key(r) for r in ROWS)
        print(f"{name} groups={len(groups)} k={k_anonymity(ROWS, key)}")
