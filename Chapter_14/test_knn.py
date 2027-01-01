# SPDX-License-Identifier: MIT
## @file test_knn.py
# @brief AI from the Ground Up - Chapter 14.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
import numpy as np
from knn_project import generate,split,compare,FEATURES
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
## @brief Unit tests for knn_project.py.
class TestKNN(unittest.TestCase):
    ## @brief Test: groups.
    def test_groups(self):
        d=generate();self.assertEqual(d.component_class.value_counts().tolist(),[100]*3)
        tr,v,t=split(d);self.assertEqual((len(tr),len(v),len(t)),(180,60,60))
    ## @brief Test: manual vote.
    def test_manual_vote(self):
        m=KNeighborsClassifier(n_neighbors=3).fit([[1],[2],[4],[8]],["A","A","B","B"])
        self.assertEqual(m.predict([[3]])[0],"A")
    ## @brief Test: scale distance.
    def test_scale_distance(self):
        scaler=StandardScaler().fit([[30,800],[50,1200]])
        q=np.array([[40,1000]]);x=np.array([[60,1010],[41,1200]])
        self.assertEqual(np.linalg.norm(x-q,axis=1).argmin(),0)
        self.assertEqual(np.linalg.norm(scaler.transform(x)-scaler.transform(q),axis=1).argmin(),1)
    ## @brief Test: comparison.
    def test_comparison(self):
        table,key,accuracy,p=compare(generate());self.assertEqual(len(table),10);self.assertEqual(len(p),60)
        self.assertEqual(key,(bool(table.iloc[0].scaled),int(table.iloc[0].k)))
        self.assertTrue(0<=accuracy<=1)
    ## @brief Test: main() still writes its two output CSVs (added 1 January 2027 after a regression).
    def test_main_writes_outputs(self):
        import tempfile, io, contextlib, pathlib, knn_project
        saved=knn_project.HERE
        with tempfile.TemporaryDirectory() as tmp:
            knn_project.HERE=pathlib.Path(tmp)
            try:
                with contextlib.redirect_stdout(io.StringIO()): knn_project.main()
            finally:
                knn_project.HERE=saved
            for name in ("validation_results.csv","test_predictions.csv","synthetic_components.csv"):
                self.assertTrue((pathlib.Path(tmp)/name).exists(),name)
if __name__=="__main__":unittest.main()
