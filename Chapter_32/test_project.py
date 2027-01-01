# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 32.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from prompt_project import CASES, PROMPTS, score, score_detail

## @brief Unit tests for prompt_project.py (authored fixtures, no live model).
class Tests(unittest.TestCase):
    ## @brief Test: structured fixtures all pass schema and content.
    def test_fixture(self):
        self.assertEqual(sum(all(score(c["structured"], c)) for c in CASES), 4)
    ## @brief Test: strict schema failures.
    def test_failures(self):
        for bad in ("hello", "[]", '{"status":"wrong","source":"A"}'):
            self.assertFalse(score_detail(bad, CASES[0])["schema_ok"])
        self.assertEqual(score('{"status":"within","source":"X"}', CASES[0]),
                         (True, True, False))
    ## @brief Test: schema and content failures are reported separately.
    def test_schema_vs_content(self):
        # Case B baseline: right status in prose, wrong format.
        detail = score_detail(CASES[1]["baseline"], CASES[1])
        self.assertEqual(detail, {"schema_ok": False, "status_ok": True,
                                  "source_ok": False, "failure_mode": "schema+content"})
        # Case C baseline: perfect format, wrong content.
        detail = score_detail(CASES[2]["baseline"], CASES[2])
        self.assertEqual(detail["failure_mode"], "content")
        self.assertTrue(detail["schema_ok"])
        # Case D baseline: right status, wrong source cited.
        detail = score_detail(CASES[3]["baseline"], CASES[3])
        self.assertEqual((detail["status_ok"], detail["source_ok"]), (True, False))
    ## @brief Test: both prompt texts are present for inspection.
    def test_prompts_shown_not_sent(self):
        self.assertIn("{source}", PROMPTS["baseline"])
        self.assertIn("JSON only", PROMPTS["structured"])
