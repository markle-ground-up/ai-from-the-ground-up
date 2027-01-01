# SPDX-License-Identifier: MIT
## @file test_checkpoints.py
# @brief AI from the Ground Up - Cumulative IEMS project.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Verify snapshots, reference results and key contracts using the standard library."""
import importlib.util, json, math, subprocess, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
FOLDERS=sorted(p for p in ROOT.iterdir() if p.is_dir() and p.name[:2].isdigit())
spec=importlib.util.spec_from_file_location("monitor", ROOT/"09_integration"/"monitor.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
## @brief Unit tests for the cumulative project snapshots.
class TestProject(unittest.TestCase):
    ## @brief Compare two JSON values, allowing floating-point rounding.
    #  @param a  Expected value.
    #  @param b  Actual value.
    def assert_json_close(self,a,b):
        if isinstance(a,dict):
            self.assertEqual(a.keys(),b.keys())
            for k in a:self.assert_json_close(a[k],b[k])
        elif isinstance(a,list):
            self.assertEqual(len(a),len(b))
            for x,y in zip(a,b):self.assert_json_close(x,y)
        elif isinstance(a,float):
            self.assertTrue(math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10))
        else:self.assertEqual(a,b)
    ## @brief Test: all snapshots.
    def test_all_snapshots(self):
        self.assertEqual(len(FOLDERS),9)
        prior=None
        for i,p in enumerate(FOLDERS,1):
            with self.subTest(checkpoint=i):
                actual=json.loads(subprocess.check_output([sys.executable,str(p/"monitor.py")],text=True))
                self.assert_json_close(actual,json.loads((p/"reference_output.json").read_text()))
                self.assertEqual("final_test" in actual,i==9)
                if prior:
                    self.assert_json_close({k:actual[k] for k in prior},prior)
                prior=actual
    ## @brief Test: disjoint splits.
    def test_disjoint_splits(self):
        g=m.partition(m.load_rows())
        self.assertEqual({k:len(v) for k,v in g.items()},{"train":72,"validation":24,"test":24})
        a,b,c=[{r["id"] for r in v} for v in g.values()]
        self.assertFalse(a&b or a&c or b&c)
    ## @brief Test: invalid data.
    def test_invalid_data(self):
        rows=m.load_rows()
        with self.assertRaises(ValueError):m.partition(rows+[rows[0]])
        with self.assertRaises(ValueError):m.partition([dict(r,load=math.nan) if i==0 else r for i,r in enumerate(rows)])
    ## @brief Test: adapter and routing.
    def test_adapter_and_routing(self):
        g=m.partition(m.load_rows());model=m.fit_regression(g["train"])
        t=m.fit_threshold(g["train"]);cutoff=m.calibrate(model,g["validation"])
        self.assertEqual(m.inspect_reading({"load":None},model,t,cutoff,None,"threshold")["prediction"],None)
        self.assertEqual(m.inspect_reading({"load":math.inf,"temperature":1,"vibration":1},model,t,cutoff,None,"threshold")["prediction"],None)
        self.assertEqual(m.inspect_reading(g["validation"][0],model,t,cutoff,None,"threshold")["status"],"ok")
        self.assertEqual(m.route("unrelated")["sources"],[])
        self.assertEqual(len(m.route("review anomaly")["sources"]),2)
    ## @brief Test: fitted models and calibration.
    def test_fitted_models_and_calibration(self):
        g=m.partition(m.load_rows());model=m.fit_regression(g["train"])
        self.assertLess(m.regression_report(g,model)["model_mae"],m.regression_report(g,model)["baseline_mae"])
        t=m.fit_threshold(g["train"]);self.assertEqual(t,3.2)
        c=m.calibrate(model,g["validation"]);self.assertEqual(m.anomaly_report(model,c,g["validation"])["validation_alerts"],2)
    ## @brief Test: labels are not the hand rule.
    def test_labels_are_not_the_hand_rule(self):
        rows=m.load_rows()
        self.assertTrue(any(r["review"]!=int(r["vibration"]>=3) for r in rows))
    ## @brief Test: neuron converged.
    def test_neuron_converged(self):
        g=m.partition(m.load_rows()); neuron,history=m.train_neuron(g["train"])
        self.assertLess(history[-1],history[0]); self.assertLess(abs(history[1]-history[2]),1e-3)
    ## @brief Test: boolean is not a reading.
    def test_boolean_is_not_a_reading(self):
        g=m.partition(m.load_rows());model=m.fit_regression(g["train"])
        r=dict(g["validation"][0],vibration=True)
        self.assertIsNone(m.inspect_reading(r,model,3.2,2.0,None,"threshold")["prediction"])
    ## @brief Test selection is based on validation and the adapter actually uses that choice.
    def test_validation_selected_adapter(self):
        groups=m.partition(m.load_rows()); train=groups["train"]; val=groups["validation"]
        model=m.fit_regression(train); threshold=m.fit_threshold(train); cutoff=m.calibrate(model,val)
        neuron,_=m.train_neuron(train); selection=m.select_review_model(val,threshold,neuron)
        self.assertEqual(selection["selected"],"neuron")
        self.assertEqual(selection["validation_accuracy"]["neuron"],1)
        # The selection margin is weak evidence and must be reported as such:
        # 2 discordant rows out of 24, exact McNemar p=0.5.
        self.assertEqual(selection["validation_rows"],24)
        self.assertEqual(selection["margin_rows"],2)
        self.assertEqual(selection["discordant"],{"neuron_only":2,"threshold_only":0})
        self.assertEqual(selection["mcnemar_exact_p"],0.5)
        # The anomaly alert count is in-sample calibration, labelled in output.
        self.assertIn("in-sample",m.anomaly_report(model,cutoff,val)["calibration"])
        # At least one validation fixture has different predictions; exercise that exact case.
        disagreement=next(r for r in val if m.neuron_predict(neuron,r)!=int(r["vibration"]>=threshold))
        actual=m.inspect_reading(disagreement,model,threshold,cutoff,neuron,selection["selected"])
        self.assertEqual(actual["review"],m.neuron_predict(neuron,disagreement))
        self.assertNotEqual(actual["review"],int(disagreement["vibration"]>=threshold))
        self.assertEqual(actual["review_model"],"neuron")
        self.assertEqual(m.inspect_reading({"load":None},model,threshold,cutoff,neuron,"neuron")["prediction"],None)
        # A tie should select the simpler model, not use held-out results as a tiebreaker.
        agreement=next(r for r in val if m.neuron_predict(neuron,r)==int(r["vibration"]>=threshold))
        self.assertEqual(m.select_review_model([agreement],threshold,neuron)["selected"],"threshold")
        final=m.final_report(groups,model,threshold,cutoff,neuron,selection["selected"])
        self.assertEqual(final["selected_review_accuracy"],23/24)
        self.assertEqual(final["selected_review_model"],"neuron")
if __name__=="__main__":unittest.main(verbosity=2)
