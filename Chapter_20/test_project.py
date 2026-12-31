# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 20.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from density_project import compare
## @brief Unit tests for density_project.py.
class Tests(unittest.TestCase):
    ## @brief Test: moons.
    def test_moons(self):
        r,p=compare()
        self.assertEqual(len(p),300)
        self.assertEqual(len(r),7)
        self.assertEqual(int(r.loc[r.model=="DBSCAN 0.10","noise"].iloc[0]),6)
    ## @brief Test: shapes.
    def test_shapes(self):
        r,_=compare()
        a=r.set_index("model")
        self.assertAlmostEqual(a.loc["DBSCAN 0.15","ARI_all"],1)
        self.assertAlmostEqual(a.loc["Single","ARI_all"],1)
        self.assertGreater(a.loc["K-means","silhouette_nonnoise"],a.loc["DBSCAN 0.15","silhouette_nonnoise"])
    ## @brief Test: linkage.
    def test_linkage(self):
        d=[abs(a-b) for a in [0,1] for b in [5,8]]
        self.assertEqual((min(d),max(d),sum(d)/len(d)),(4,8,6))
if __name__=="__main__":unittest.main()
