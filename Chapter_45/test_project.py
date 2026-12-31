# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 45.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from ml_project import *
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: data.
    def test_data(self):
        X,y=dataset()
        self.assertEqual((X.shape,len(y)),((600,4),600));self.assertEqual(X.width.isna().sum(),30)
    ## @brief Test: pipeline.
    def test_pipeline(self):
        X,y=dataset();p=make_pipe(LogisticRegression(max_iter=500));p.fit(X.iloc[:480],y[:480])
        self.assertEqual(sum(p.named_steps["select"].get_support()),5)
        row=X.iloc[[0]].copy();row["batch_type"]="NEW"
        self.assertEqual(len(p.predict(row)),1)
