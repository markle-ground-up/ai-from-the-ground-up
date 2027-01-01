# SPDX-License-Identifier: MIT
## @file prompt_project.py
# @brief AI from the Ground Up - Chapter 32.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Score authored output fixtures. No live model is called or evaluated.

Scope: the prompts below are shown so the design choice is visible and
criticizable, but they are never sent anywhere. Both response sets are
authored fixtures -- the structured set is correct by construction and
the baseline set is written to fail -- so the contrast demonstrates
output validation, not a measured improvement from prompting. No model,
temperature, or repeated sampling is involved, and no model results are
claimed. Schema (format) failure and content failure are scored
separately: a prose answer can state the right status while failing the
schema, and well-formed JSON can state the wrong status.
"""
import json
import re

PROMPTS = {
    "baseline": "Is this sample within its limit? {source}",
    "structured": (
        "Answer with JSON only, exactly "
        '{"status": "within"|"above"|"unknown", "source": "<sample id>"}. '
        "Use \"unknown\" if the temperature is unavailable; a value equal "
        "to the limit is \"within\". Sample: {source}"),
}
CASES=[
 {"id":"A","source":"Sample A: 21 C, limit 25 C.","expected":"within","baseline":"Looks fine.","structured":'{"status":"within","source":"A"}'},
 {"id":"B","source":"Sample B: 31 C, limit 25 C.","expected":"above","baseline":"Probably above limit.","structured":'{"status":"above","source":"B"}'},
 {"id":"C","source":"Sample C: temperature unavailable, limit 25 C.","expected":"unknown","baseline":'{"status":"within","source":"C"}',"structured":'{"status":"unknown","source":"C"}'},
 {"id":"D","source":"Sample D: 25 C, limit 25 C.","expected":"within","baseline":'{"status":"within","source":"E"}',"structured":'{"status":"within","source":"D"}'}]
STATUSES = ("within", "above", "unknown")

## @brief Extract the status a response states, in JSON or in prose.
#  @return The stated status, or None if none is stated.
def stated_status(text):
    try:
        data = json.loads(text)
    except (ValueError, TypeError):
        data = None
    if isinstance(data, dict) and data.get("status") in STATUSES:
        return data["status"]
    found = [word for word in STATUSES if re.search(rf"\b{word}\b", text or "")]
    return found[0] if len(found) == 1 else None

## @brief Score one response, separating schema failure from content failure.
#  @param text  Response text (authored fixture).
#  @param case  Test case with expected values.
#  @return Dict: schema_ok, status_ok and source_ok (content, judged
#          independently of format), and failure_mode in
#          {"none", "schema", "content", "schema+content"}.
def score_detail(text, case):
    try:
        data = json.loads(text)
    except (ValueError, TypeError):
        data = None
    schema_ok = (isinstance(data, dict) and set(data) == {"status", "source"}
                 and data["status"] in STATUSES and isinstance(data["source"], str))
    status_ok = stated_status(text) == case["expected"]
    source_ok = isinstance(data, dict) and data.get("source") == case["id"]
    content_ok = status_ok and source_ok
    failure = ("none" if schema_ok and content_ok else
               "schema" if content_ok else
               "content" if schema_ok else "schema+content")
    return {"schema_ok": schema_ok, "status_ok": status_ok,
            "source_ok": source_ok, "failure_mode": failure}

## @brief Backward-compatible tuple (schema, status, source), now decoupled:
#  content columns no longer collapse to False when the schema fails.
def score(text, case):
    detail = score_detail(text, case)
    return detail["schema_ok"], detail["status_ok"], detail["source_ok"]

## @brief Score both authored fixture sets and print the totals.
def main():
    print("authored fixtures only; no live model was called or evaluated")
    for mode in ("baseline", "structured"):
        details = [score_detail(case[mode], case) for case in CASES]
        print(mode,
              "schema", sum(d["schema_ok"] for d in details),
              "status_content", sum(d["status_ok"] for d in details),
              "source_content", sum(d["source_ok"] for d in details),
              "all", sum(d["failure_mode"] == "none" for d in details),
              "of", len(CASES),
              "failures", [d["failure_mode"] for d in details])

if __name__ == "__main__":
    main()
