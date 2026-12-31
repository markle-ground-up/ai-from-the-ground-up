# SPDX-License-Identifier: MIT
## @file risk_project.py
# @brief AI from the Ground Up - Chapter 40.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Fictional defensive design review; no connection to any real system."""
REGISTER=[
 {"asset":"measurement records","concern":"unnecessary disclosure","likelihood":3,"impact":3,"control":"limit fields and access","owner":"data steward"},
 {"asset":"model artifact","concern":"incorrect version","likelihood":2,"impact":3,"control":"verify approved version","owner":"model maintainer"},
 {"asset":"local summary","concern":"unavailable report","likelihood":2,"impact":2,"control":"document recovery procedure","owner":"service maintainer"},
 {"asset":"demo display","concern":"outdated label","likelihood":1,"impact":2,"control":"review display labels","owner":"application maintainer"}]
## @brief Calculate risk priority as likelihood times impact.
#  @param likelihood  Rating 1 to 3.
#  @param impact      Rating 1 to 3.
#  @return Priority 1 to 9.
#  @throws ValueError if a rating is not an integer from 1 to 3.
def priority(likelihood,impact):
    if type(likelihood) is not int or type(impact) is not int or not (1<=likelihood<=3 and 1<=impact<=3):
        raise ValueError("rating must be an integer from 1 to 3")
    return likelihood*impact
## @brief Sort risks by priority, highest first.
#  @param records  Risk register entries.
#  @return Sorted list.
def ranked(records):
    return sorted(records,key=lambda r:(-priority(r["likelihood"],r["impact"]),r["asset"]))
## @brief Print the ranked risk register.
def main():
    for r in ranked(REGISTER):print(priority(r["likelihood"],r["impact"]),r["asset"],"|",r["control"],"|",r["owner"])
if __name__=="__main__":main()
