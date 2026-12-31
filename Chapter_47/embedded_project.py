# SPDX-License-Identifier: MIT
## @file embedded_project.py
# @brief AI from the Ground Up - Chapter 47.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Synthetic stream, fixed integer inference and missing-data handling."""
SAMPLES=[(8,4),(2,8),(12,8),None,(3,0),(0,8)]
EXPECTED=[1,0,1,None,1,0]
## @brief Apply the integer rule, matching the Arduino sketch.
#  @param row  Two signed int8 codes, or None for a missing sample.
#  @return 0, 1 or None.
#  @throws ValueError if the row is not two int8 values.
def infer(row):
    if row is None:return None
    if len(row)!=2 or any(type(v) is not int or not -128<=v<=127 for v in row):
        raise ValueError("two signed int8 codes required")
    return int(12*row[0]-4*row[1]-32>=0)
## @brief Print each decision and the number matching the expected results.
def main():
    results=[infer(r) for r in SAMPLES]
    for i,(r,p) in enumerate(zip(SAMPLES,results)):print(i,r,p if p is not None else "MISSING")
    print("matched decisions",sum(a==b for a,b in zip(results,EXPECTED)),"/",len(EXPECTED))
    print("valid decisions",sum(v is not None for v in results),"/",len(results))
if __name__=="__main__":main()
