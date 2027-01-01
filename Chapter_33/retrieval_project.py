# SPDX-License-Identifier: MIT
## @file retrieval_project.py
# @brief AI from the Ground Up - Chapter 33.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Local lexical retrieval over fictional laboratory documents."""
import re
from collections import Counter
from math import sqrt
DOCS={"D1":"The laboratory opens at 9 am on weekdays.",
      "D2":"The equipment checkout period is seven days.",
      "D3":"The calibration interval for the reference sensor is six months.",
      "D4":"The battery storage cabinet is in room 204.",
      "D5":"Return damaged equipment to the technician."}
QUESTIONS=[("When does the laboratory open?","D1"),("What is the equipment checkout period?","D2"),
           ("What is the calibration interval?","D3"),("Where is the battery storage cabinet?","D4"),
           ("How much does parking cost?",None),("How long may I borrow a device?", "D2")]
STOP=set("the a an is does what when where how for in at on i may much to".split())
## @brief Split text into lowercase tokens without stop words.
#  @param s  Input text.
#  @return List of tokens.
def tokens(s):return [w for w in re.findall(r"[a-z0-9]+",s.lower()) if w not in STOP]
## @brief Calculate cosine similarity of word counts.
#  @param a  First text.
#  @param b  Second text.
#  @return Similarity between 0 and 1.
def cosine(a,b):
    a,b=Counter(tokens(a)),Counter(tokens(b))
    den=sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
    return sum(v*b.get(k,0) for k,v in a.items())/den if den else 0.0
## @brief Rank documents by similarity to a question.
#  @param q  Question.
#  @param k  Number of documents.
#  @return List of (score, document ID).
def retrieve(q,k=2):
    if isinstance(k,bool) or not isinstance(k,int) or k<1:  # input check added 1 January 2027
        raise ValueError("k must be a positive integer")
    return sorted(((cosine(q,v),d) for d,v in DOCS.items()),key=lambda x:(-x[0],x[1]))[:k]
## @brief Answer from the best document, or abstain below the threshold.
#  @param q          Question.
#  @param threshold  Minimum similarity.
#  @return Tuple (document ID or None, answer text, score).
def answer(q,threshold=.25):
    score,d=retrieve(q,1)[0]
    return (d,DOCS[d],score) if score>=threshold else (None,"Insufficient matching evidence.",score)
## @brief Answer the test questions and print recall@1 and end-to-end correctness.
def main():
    for q,expected in QUESTIONS:
        d,a,score=answer(q);print(f"{d or 'ABSTAIN':7} {score:.3f} expected={expected}: {q}")
    known=[(q,d) for q,d in QUESTIONS if d]
    print("Recall@1 (positive similarity required):",sum(retrieve(q,1)[0][1]==d and retrieve(q,1)[0][0]>0 for q,d in known),"/",len(known))
    print("End-to-end source/abstention correctness:",sum(answer(q)[0]==d for q,d in QUESTIONS),"/",len(QUESTIONS))
if __name__=="__main__":main()
