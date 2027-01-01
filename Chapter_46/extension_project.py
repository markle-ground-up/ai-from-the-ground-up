# SPDX-License-Identifier: MIT
## @file extension_project.py
# @brief AI from the Ground Up - Chapter 46.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 46 extension: precision@k and recall@k when a question needs several documents (fictional rankings)."""
QUESTIONS = {  # question: (ranked document IDs returned, relevant IDs)
    "Hours and return rule": (["D1", "D2", "D3"], {"D1", "D3"}),
    "Booking": (["D2", "D3", "D1"], {"D2"}),
    "Return rule": (["D2", "D3", "D1"], {"D3"})}

## @brief Calculate precision and recall at k.
#  @param ranked    Ranked document IDs.
#  @param relevant  Set of relevant IDs.
#  @param k         Cutoff.
#  @return Tuple (precision at k, recall at k).
def at_k(ranked, relevant, k):
    if isinstance(k, bool) or not isinstance(k, int) or k < 1 or not relevant:  # input check added 1 January 2027
        raise ValueError("k must be a positive integer and relevant must be non-empty")
    hits = len(set(ranked[:k]) & relevant)
    return hits / k, hits / len(relevant)

if __name__ == "__main__":
    print("question k precision recall")
    for k in (1, 2):
        ps, rs = [], []
        for q, (ranked, rel) in QUESTIONS.items():
            p, r = at_k(ranked, rel, k); ps.append(p); rs.append(r)
            print(f"{q} | {k} | {p:.2f} | {r:.2f}")
        print(f"mean@{k} | precision {sum(ps)/len(ps):.3f} | recall {sum(rs)/len(rs):.3f}")
