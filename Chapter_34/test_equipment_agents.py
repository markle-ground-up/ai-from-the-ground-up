# SPDX-License-Identifier: MIT
## @file test_equipment_agents.py
# @brief AI from the Ground Up - Chapter 34.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from equipment_agents import *
from local_llm_router import LocalLLMRouter, decode_proposal

## @brief Unit tests for the coordinated equipment agents.
class AgentTests(unittest.TestCase):
    ## @brief Test: no benchmark reused.
    def test_no_benchmark_reused(self):
        self.assertFalse(set(q for q,_ in QUESTIONS) & set(sum(TRAIN.values(), [])))
    ## @brief Test: router result.
    def test_router_result(self):
        self.assertEqual(sum(LearnedRouter()(q)==y for q,y in QUESTIONS),12)
        self.assertEqual(sum(keyword_router(q)==y for q,y in QUESTIONS),7)
    ## @brief Test: model learned from labels.
    def test_model_learned_from_labels(self):
        self.assertEqual(MonitoringAgent()(RECORDS["M1"]),"normal")
        self.assertEqual(MonitoringAgent()(RECORDS["M2"]),"review")
        alternate=[(69,7,"normal"), (32,2,"review")]
        self.assertEqual(MonitoringAgent(alternate)(RECORDS["M2"]),"normal")
    ## @brief Test: paraphrase.
    def test_paraphrase(self):
        x=run("thermal reading please", approved=True)
        self.assertEqual(x["report"],{"source":"M1","temperature_c":38})
        self.assertEqual(x["steps"],3)
    ## @brief Test: multi agent.
    def test_multi_agent(self):
        x=run("predict the condition category","M2",approved=True)
        self.assertEqual(x["report"]["category"],"review")
        self.assertEqual(x["steps"],4)
        self.assertIn("monitoring agent",[a["role"] for a in x["trace"]])
    ## @brief Test: approval.
    def test_approval(self):
        self.assertEqual(run("show temperature")["status"],"awaiting_approval")
        self.assertIsNone(run("show temperature")["report"])
    ## @brief Test: budget.
    def test_budget(self):
        for b in range(4):
            x=run("predict the condition category",approved=True,budget=b)
            self.assertEqual(x["status"],"budget_exhausted")
            self.assertLessEqual(x["steps"],b)
            self.assertIsNone(x["report"])
    ## @brief Test: invalid record.
    def test_invalid_record(self):
        for rec in ({}, {"temperature_c":float("nan"),"vibration_index":2}, {"temperature_c":True,"vibration_index":2}):
            self.assertEqual(run("show temperature",records={"M1":rec})["status"],"invalid_record")
    ## @brief Test: unrecognized.
    def test_unrecognized(self):
        self.assertEqual(run("where is the parking lot",approved=True)["status"],"insufficient_evidence")
    ## @brief Test: invalid proposals.
    def test_invalid_proposals(self):
        for action in ("delete","release",{"action":"temperature"},None):
            x=run("show temperature",router=lambda _:action,approved=True)
            self.assertEqual(x["status"],"invalid_proposal")
            self.assertIsNone(x["report"])
            self.assertEqual(x["steps"],1)
    ## @brief Test: model failure.
    def test_model_failure(self):
        ## @brief Stand-in request function that always fails.
        #  @param _  Ignored payload.
        #  @throws RuntimeError always.
        def fail(_): raise RuntimeError()
        self.assertEqual(run("show temperature",router=fail)["status"],"model_unavailable")
    ## @brief Test: llm adapter mock.
    def test_llm_adapter_mock(self):
        requests=[]
        ## @brief Stand-in request function that records the payload and returns a fixed proposal.
        #  @param payload  Request body.
        #  @return Fixed response proposing "temperature".
        def mock(payload):
            requests.append(payload)
            return {"message":{"content":'{"action":"temperature"}'}}
        x=run("show temperature",router=LocalLLMRouter("example-local",mock),approved=True)
        self.assertEqual(x["report"]["temperature_c"],38)
        self.assertEqual(requests[0]["format"]["properties"]["action"]["enum"],list(ACTIONS))
    ## @brief Test: llm adapter rejects invalid output.
    def test_llm_adapter_rejects_invalid_output(self):
        for val in ('{"action":"release"}','{"action":"temperature","approved":true}', 'not json'):
            with self.assertRaises(ValueError):
                decode_proposal({"message":{"content":val}})
    ## @brief Test: approval strict.
    def test_approval_strict(self):
        with self.assertRaises(ValueError):run("show temperature",approved="yes")


## @brief Unit tests for serial and parallel execution.
class ParallelTests(unittest.TestCase):
    ## @brief Test: same results.
    def test_same_results(self):
        from parallel_agents import execute
        self.assertEqual(execute(False, 0), execute(True, 0))

if __name__=="__main__": unittest.main()
