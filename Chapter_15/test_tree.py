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
import pandas as pd
from tree_project import gini,split,compare,choose_winner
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
        # Validation counts are explicit, so a one-image margin cannot hide.
        for r in results.itertuples():self.assertEqual(r.val_correct,round(r.val_accuracy*360))
    ## @brief Test: an exact tie goes to the cheaper forest, whatever the row order.
    def test_tie_break(self):
        tied=pd.DataFrame({"model":["forest 100 trees","forest 50 trees"],"val_accuracy":[.975,.975]})
        self.assertEqual(choose_winner(tied),"forest 50 trees")
        self.assertEqual(choose_winner(tied.iloc[::-1]),"forest 50 trees")
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        for bad in ([],[0,0],[2,-1],[1,float('nan')]):
            with self.assertRaises(ValueError): gini(bad)
if __name__=="__main__":unittest.main()
