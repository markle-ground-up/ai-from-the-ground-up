# SPDX-License-Identifier: MIT
## @file local_llm_router.py
# @brief AI from the Ground Up - Chapter 34.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Optional local-LLM route proposal adapter for the fictional Chapter 34 task.
Requires an already installed, instructor-approved local model supporting structured
outputs and an Ollama server bound to loopback. No cloud account, download or credentials.
Only the fictional teaching questions are sent. The core chapter does not depend on this.
"""
import argparse
import http.client
import json
from equipment_agents import ACTIONS, QUESTIONS, run

SCHEMA = {
    "type": "object", "properties": {"action": {"type": "string", "enum": list(ACTIONS)}},
    "required": ["action"], "additionalProperties": False,
}
SYSTEM = (
    "Classify the fictional equipment question. Choose temperature for temperature, "
    "vibration for vibration index, assessment for an inspection category, or "
    "abstain for unsupported or ambiguous requests. Return one JSON object only "
    "matching this schema: " + json.dumps(SCHEMA)
)
## @brief Read the action proposed by the local model as data, never as code.
#  @param response  Parsed response from the local server.
#  @return Allowed action name.
#  @throws ValueError if the proposal is not an allowed action.
def decode_proposal(response):
    """Treat the model output as data. Never execute generated text."""
    body = json.loads(response["message"]["content"])
    if type(body) is not dict or set(body) != {"action"}:
        raise ValueError("wrong proposal schema")
    action = body["action"]
    if type(action) is not str or action not in ACTIONS:
        raise ValueError("unknown action")
    return action

## @brief Send a chat request to the local Ollama server.
#  @param payload  Request body.
#  @param timeout  Timeout in seconds.
#  @return Parsed JSON response.
def request_local(payload, timeout=30):
    # Direct loopback connection; no proxy settings or redirects.
    c = http.client.HTTPConnection("127.0.0.1", 11434, timeout=timeout)
    try:
        c.request("POST", "/api/chat", body=json.dumps(payload),
                  headers={"Content-Type": "application/json"})
        r = c.getresponse()
        if r.status != 200:
            raise RuntimeError("local model request unsuccessful")
        raw = r.read(128_001)
        if len(raw)>128_000:
            raise ValueError("response too large")
        return json.loads(raw)
    finally:
        c.close()

## @brief Question router that asks a local language model for a proposed action.
class LocalLLMRouter:
    ## @brief Create the router for a named local model.
    #  @param model    Local model name (cloud models are refused).
    #  @param request  Function that sends the request (replaceable in tests).
    #  @throws ValueError if the model name is empty, too long or names a cloud model.
    def __init__(self, model, request=request_local):
        if not model or "cloud" in model.lower() or len(model)>128:
            raise ValueError("choose a known local, non-cloud model")
        self.model, self.request = model, request
    ## @brief Ask the local model to propose an action for a question.
    #  @param question  Question.
    #  @return Allowed action name.
    def __call__(self, question):
        payload = {"model": self.model, "stream": False, "format": SCHEMA,
                   "options":{"temperature":0, "num_predict":128},
                   "messages":[{"role":"system","content":SYSTEM},
                               {"role":"user","content":question}]}
        return decode_proposal(self.request(payload))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Test approved local model on fictional questions only.")
    parser.add_argument("--model", required=True, help="exact name of an installed local model")
    args = parser.parse_args()
    router = LocalLLMRouter(args.model)
    correct=0; failures=0
    for q,expected in QUESTIONS:
        try:
            action=router(q)
            correct += action==expected
            print(expected, action, q)
        except Exception:
            failures+=1
            print(expected, "MODEL ERROR", q)
    print("Correct:", correct, "/",len(QUESTIONS), "Model errors:",failures)
    if not failures:
        print(run("predict the condition category", "M2", router=router, approved=False))
