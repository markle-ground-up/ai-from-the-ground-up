# SPDX-License-Identifier: MIT
## @file document_project.py
# @brief AI from the Ground Up - Chapter 46.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Deterministic local retrieval and source-linked text assembly, not a live LLM."""
DOCS={"D1":("hours","The fictional lab opens at 9 am."),
      "D2":("booking","Equipment reservations are recorded at the desk."),
      "D3":("return","Return equipment to the desk within seven days.")}
QUESTIONS=[("What are the hours?",["D1"]),("How does booking work?",["D2"]),
           ("What is the return rule?",["D3"]),("What are the hours and return rule?",["D1","D3"]),
           ("What is the parking charge?",[])]
## @brief Return the documents whose tag appears in the question.
#  @param q  Question.
#  @return List of claims with source and text.
def answer(q):
    words=set(q.lower().replace("?","").split())
    result=[{"source":key,"text":text} for key,(tag,text) in DOCS.items() if tag in words]
    return result
## @brief Check that a claim quotes its source exactly.
#  @param claim  Claim dict.
#  @return True if grounded.
def valid(claim):
    d=DOCS.get(claim.get("source"))
    return d is not None and claim.get("text")==d[1]
## @brief Answer the questions and print correctness and grounding.
def main():
    correct=0;grounded=total=0
    for question,expected in QUESTIONS:
        claims=answer(question);ids=[c["source"] for c in claims]
        correct+=ids==expected;grounded+=sum(valid(c) for c in claims);total+=len(claims)
        print(question, ids or "ABSTAIN")
    print("correct source/abstention",correct,"/",len(QUESTIONS))
    print("supported claims",grounded,"/",total)
if __name__=="__main__":main()
