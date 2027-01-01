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

"""Deterministic local retrieval and source-linked text assembly, not a live LLM.

The assistant is an honestly labelled non-LLM baseline: it returns a document
verbatim when the document's tag word appears in the question. It does not
generate text. The evaluation below is built so that it can fail: development
questions (authored alongside the documents) are reported separately from a
held-out set whose expected behaviour was fixed before running, against a pass
criterion stated before the held-out results.
"""
import math
import re

DOCS={"D1":("hours","The fictional lab opens at 9 am."),
      "D2":("booking","Equipment reservations are recorded at the desk."),
      "D3":("return","Return equipment to the desk within seven days.")}
# Development questions: written with the documents, using the tag words
# verbatim. A perfect score here is expected by construction and is not
# evidence that the assistant works on new questions.
QUESTIONS=[("What are the hours?",["D1"]),("How does booking work?",["D2"]),
           ("What is the return rule?",["D3"]),("What are the hours and return rule?",["D1","D3"]),
           ("What is the parking charge?",[])]
# Held-out questions: expected sources/abstention fixed before evaluation and
# the baseline was not tuned on them. They probe paraphrase, punctuation,
# negation and unanswerable topics, so the baseline can and does fail some.
HELD_OUT=[("When does the lab open?",["D1"]),            # paraphrase: no tag word
          ("What are the hours, please?",["D1"]),       # punctuation attached to tag
          ("What is the return deadline?",["D3"]),
          ("How does booking work and what is the return rule?",["D2","D3"]),
          ("This is not a booking question, what are the hours?",["D1"]),  # negation
          ("Is parking free?",[]),                      # unanswerable: abstain
          ("Tell me the hours?",["D1"]),
          ("What is the wifi password?",[])]            # unanswerable: abstain
# Pass criterion, declared before the held-out evaluation is run: at least
# 75% of held-out questions with correct source/abstention, and every claim
# the system makes supported by its cited source.
PASS_MIN_FRACTION=0.75
STOPWORDS={"a","an","the","is","are","do","does","what","when","where","how",
           "i","you","to","at","in","on","of","for","and","or","must","be",
           "it","this","that","me","am"}
NUMBER_WORDS={"one","two","three","four","five","six","seven","eight","nine",
              "ten","eleven","twelve"}

## @brief Return the documents whose tag appears in the question.
#  @param q  Question.
#  @return List of claims with source and text.
def answer(q):
    words=set(q.lower().replace("?","").split())
    result=[{"source":key,"text":text} for key,(tag,text) in DOCS.items() if tag in words]
    return result

## @brief Content words of a text: lower-cased, punctuation removed, stopwords dropped.
#  @param text  Text.
#  @return Set of content words.
def content_words(text):
    return {w for w in re.findall(r"[a-z0-9]+",text.lower()) if w not in STOPWORDS}

## @brief Check that a claim quotes its source exactly (retrieval sanity check only).
#  @param claim  Claim dict.
#  @return True if the claim text equals the cited document text.
def exact_quote(claim):
    d=DOCS.get(claim.get("source"))
    return d is not None and claim.get("text")==d[1]

## @brief Check that a claim is supported by its cited source.
#  Simplified citation/entailment-style proxy, standard library only. A claim
#  is supported when (1) every number it states (digit or number word) appears
#  in the source, (2) at least half of its content words appear in the source,
#  so a correct paraphrase passes while invented content fails, and (3) when a
#  question is given, the question shares a content word with the claim, its
#  source or the source tag, so an exact quote that does not address the
#  question fails. Word overlap is a teaching proxy, not proof of entailment:
#  it can be fooled, e.g. by swapped roles or a dropped "not".
#  @param claim     Claim dict with source and text.
#  @param question  Optional question the claim is meant to answer.
#  @return True if supported.
def valid(claim,question=None):
    d=DOCS.get(claim.get("source"))
    if d is None:
        return False
    tag,source_text=d
    claim_words=content_words(claim.get("text",""))
    source_words=content_words(source_text)
    if not claim_words:
        return False
    numbers=lambda words:{w for w in words if w.isdigit() or w in NUMBER_WORDS}
    if not numbers(claim_words)<=numbers(source_words):
        return False
    if 2*len(claim_words&source_words)<len(claim_words):
        return False
    if question is not None:
        asked=content_words(question)
        if asked and not asked&(claim_words|source_words|{tag}):
            return False
    return True

## @brief Evaluate an answering function against expected sources/abstentions.
#  @param cases      List of (question, expected source IDs) pairs.
#  @param answer_fn  Function mapping a question to a list of claims.
#  @return Dict with correct/total, supported/claims and the pass verdict.
def evaluate(cases,answer_fn=answer):
    correct=supported=claims=0
    for question,expected in cases:
        made=answer_fn(question)
        correct+=[c["source"] for c in made]==expected
        supported+=sum(valid(c,question) for c in made)
        claims+=len(made)
    passed=(bool(cases) and correct/len(cases)>=PASS_MIN_FRACTION
            and claims>0 and supported==claims)
    return {"correct":correct,"total":len(cases),"supported":supported,
            "claims":claims,"passed":passed}

## @brief Report development scores, then held-out scores against the criterion.
def main():
    print("Development questions (authored with the documents; not held out):")
    for question,expected in QUESTIONS:
        ids=[c["source"] for c in answer(question)]
        print(question, ids or "ABSTAIN")
    dev=evaluate(QUESTIONS)
    print("correct source/abstention",dev["correct"],"/",dev["total"])
    print("supported claims",dev["supported"],"/",dev["claims"])
    needed=math.ceil(PASS_MIN_FRACTION*len(HELD_OUT))
    print("Held-out evaluation (expected behaviour fixed before running;"
          " baseline not tuned on these questions):")
    print(f"pass criterion, stated before evaluation: at least {needed} /"
          f" {len(HELD_OUT)} held-out questions correct and every claim supported")
    for question,expected in HELD_OUT:
        ids=[c["source"] for c in answer(question)]
        print(question, ids or "ABSTAIN","expected",expected or "ABSTAIN",
              "correct" if ids==expected else "INCORRECT")
    held=evaluate(HELD_OUT)
    print("held-out correct source/abstention",held["correct"],"/",held["total"])
    print("held-out supported claims",held["supported"],"/",held["claims"])
    print("held-out verdict:","PASS" if held["passed"] else
          "FAIL (pass criterion not met; the baseline is not good enough yet)")
if __name__=="__main__":main()
