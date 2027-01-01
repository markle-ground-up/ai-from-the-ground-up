# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 25.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
from framework_project import data,train_numpy,evaluate,run,timed_train
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: split.
    def test_split(self):
        X,y,tr,va,te=data()
        self.assertEqual(tuple(map(len,(tr,va,te))),(1077,360,360))
        self.assertEqual(len(set(np.r_[tr,va,te])),1797)
    ## @brief Test: numpy.
    def test_numpy(self):
        X,y,tr,va,te=data();p,_=train_numpy()
        self.assertEqual(sum(v.size for v in p),2410)
        self.assertAlmostEqual(evaluate(X[te],y[te],p)[1],344/360)
    ## @brief Test: timing uses warm-up plus repeated runs and a median.
    def test_timed_train_repeats(self):
        result=timed_train("numpy",dataset=data(),steps=5,threads=1,repeats=2)
        self.assertEqual(len(result["times"]),2)
        self.assertGreaterEqual(result["median_seconds"],min(result["times"]))
        self.assertLessEqual(result["median_seconds"],max(result["times"]))
        self.assertEqual(sum(v.size for v in result["parameters"]),2410)
    ## @brief Test: an uninstalled backend is skipped, not timed.
    def test_missing_backend_skipped(self):
        import importlib.util
        for which,module in [("torch","torch"),("tensorflow","tensorflow")]:
            if importlib.util.find_spec(module) is None:
                self.assertIsNone(run(which,dataset=data()))
    ## @brief Test: malformed input is refused with ValueError (added 1 January 2027).
    def test_input_checks_2027(self):
        for bad in ({'threads':0},{'repeats':0},{'threads':True}):
            with self.assertRaises(ValueError): run('numpy',dataset=data(),**bad)
