# SPDX-License-Identifier: MIT
## @file test_advanced_studies.py
# @brief Acceptance tests for the advanced IEMS studies.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Developed with AI assistance; preserve third-party notices.
import unittest
import advanced_studies as a

## @brief Check the authored offline cases.
class TestStudies(unittest.TestCase):
    ## @brief Fit once on the original training split.
    @classmethod
    def setUpClass(cls):
        cls.fitted=a.prepare()
    ## @brief Fixed guidance includes an intentionally failing punctuation case.
    def test_guidance(self):
        g=a.guidance_study();self.assertEqual((g["passed"],g["total"]),(5,6))
        self.assertEqual(g["cases"][-1]["question"],"review?")
        self.assertFalse(g["cases"][-1]["pass"])
    ## @brief The latency study is illustrative arithmetic with positive and negative slack.
    def test_budget(self):
        b=a.budget_study();self.assertEqual([x["slack_ms"] for x in b["cases"]],[65,-10])
    ## @brief Invalid inputs abstain, including boolean and infinity.
    def test_inputs(self):
        self.assertEqual(a.input_study(self.fitted),{"total":6,"valid":2,"rejected":4,"invalid_without_prediction":4})
    ## @brief Locally generated JSON preserves the selected model and predictions.
    def test_artifact(self):
        r=a.artifact_study(self.fitted);self.assertEqual((r["matched"],r["total"],r["review_model"]),(24,24,"neuron"))
    ## @brief Paired comparisons report both directions rather than just two percentages.
    def test_paired(self):
        self.assertEqual(a.paired_study(self.fitted),{"both_correct":22,"neuron_only":2,"threshold_only":0,"neither":0})
    ## @brief Evidence report identifies a failed and an unrun requirement.
    def test_evidence(self):
        e=a.evidence_study(a.guidance_study(),a.input_study(self.fitted),a.artifact_study(self.fitted))
        self.assertEqual(e,{"guidance_exact":"fail","missing_rejection":"pass","artifact_parity":"pass","real_sensor_validation":"not run"})

if __name__=="__main__":unittest.main(verbosity=2)
