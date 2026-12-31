# SPDX-License-Identifier: MIT
## @file tiny_project.py
# @brief AI from the Ground Up - Chapter 37.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Fixed-point linear threshold demonstration, not a trained neural model."""
from math import floor
W=(0.75,-0.25); B=-0.125; SCALE=0.0625; WS=0.0625
CASES=[(0.5,0.25),(0.125,0.5),(0.75,0.5),(0.1875,0.0),(0.16,0.0)]
## @brief Quantize a value to a signed 8-bit code with half-away-from-zero rounding.
#  @param x  Value.
#  @param s  Scale.
#  @return Code clipped to -128..127.
def quantize(x,s):
    # Round half away from zero; saturate to signed int8.
    return max(-128,min(127,(1 if x>=0 else -1)*floor(abs(x)/s+0.5)))
## @brief Calculate the floating-point score.
#  @param x  Input pair.
#  @return Score.
def floating(x):return sum(a*b for a,b in zip(x,W))-0.125
## @brief Calculate the integer accumulator and its dequantized value.
#  @param x  Input pair.
#  @return Tuple (accumulator, dequantized score).
def integer(x):
    q=[quantize(a,SCALE) for a in x];w=[quantize(a,WS) for a in W]
    bias=round(B/(SCALE*WS))
    acc=sum(a*b for a,b in zip(q,w))+bias
    return acc,acc*SCALE*WS
## @brief Compare floating-point and integer decisions for each case.
def main():
    matches=0
    for x in CASES:
        f=floating(x);a,q=integer(x);matches+=((f>=0)==(q>=0))
        print(x,"float",round(f,6),"acc",a,"int8 score",round(q,6),"same", (f>=0)==(q>=0))
    print("agreement",matches,"/",len(CASES))
if __name__=="__main__":main()
