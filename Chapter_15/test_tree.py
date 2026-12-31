# SPDX-License-Identifier: MIT
## @file test_tree.py
# @brief AI from the Ground Up - Chapter 15.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from tree_project import gini,split,compare
## @brief Unit tests for tree_project.py.
class TestTree(unittest.TestCase):
    ## @brief Test: gini.
    def test_gini(self):
        self.assertAlmostEqual(gini([4,4]),.5);self.assertAlmostEqual(gini([8,0]),0)
        self.assertAlmostEqual(.5-(5/8*gini([4,1])+3/8*gini([0,3])),.3)
    ## @brief Test: dataset.
    def test_dataset(self):
        d,tr,v,t=split();self.assertEqual(d.data.shape,(1797,64));self.assertEqual(d.images.shape,(1797,8,8))
        self.assertEqual(len(set(tr)|set(v)|set(t)),1797)
    ## @brief Test: compare.
    def test_compare(self):
        results,winner,a,cm,p=compare()
        self.assertEqual(len(results),7);self.assertEqual(winner,results.iloc[0].model);self.assertEqual(cm.sum(),len(p));self.assertTrue(0<=a<=1)
if __name__=="__main__":unittest.main()
