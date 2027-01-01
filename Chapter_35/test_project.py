# SPDX-License-Identifier: MIT
## @file test_project.py
# @brief AI from the Ground Up - Chapter 35.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from iot_project import READINGS, LocalRouter, aggregate, topic_matches
import math
## @brief Unit tests for this chapter's programs.
class Tests(unittest.TestCase):
    ## @brief Test: windows.
    def test_windows(self):
        a,b=aggregate(READINGS)
        self.assertAlmostEqual(a['mean_c'],64/3)
        self.assertEqual((a['valid'],b['valid'],b['start_s'],b['mean_c']),(3,4,8,23.5))
    ## @brief Test: missing and routing.
    def test_missing_and_routing(self):
        self.assertIsNone(aggregate([None])[0]['mean_c'])
        r=LocalRouter();a=[];r.subscribe("a",a.append);r.publish("b",{"v":1});self.assertEqual(a,[])
        r.publish("a",{"v":2});self.assertEqual(a,[{"v":2}])

    ## @brief Test: wildcard delivery (+ one level, # the rest).
    def test_wildcard_delivery(self):
        r=LocalRouter();plus=[];hash_=[];exact=[]
        r.subscribe("lab/+/summary",plus.append)
        r.subscribe("lab/#",hash_.append)
        r.subscribe("lab/sensor/summary",exact.append)
        self.assertEqual(r.publish("lab/sensor/summary",{"v":1}),3)
        self.assertEqual((len(plus),len(hash_),len(exact)),(1,1,1))
        self.assertEqual(r.publish("lab/sensor/deep/summary",{"v":2}),1)  # only lab/#
        self.assertEqual(r.publish("other/sensor/summary",{"v":3}),0)
        self.assertTrue(topic_matches("lab/#","lab"))
        self.assertFalse(topic_matches("lab/+","lab"))
        with self.assertRaises(ValueError): topic_matches("lab/#/x","lab/a/x")
        with self.assertRaises(ValueError): r.publish("lab/+/summary",{"v":4})
    ## @brief Test: non-finite and non-numeric readings are invalid, not valid.
    def test_nonfinite_readings_invalid(self):
        row=aggregate([float("nan"),float("inf"),20.0,True])[0]
        self.assertEqual((row["valid"],row["invalid"],row["mean_c"]),(1,3,20.0))
        self.assertIsNone(aggregate([float("nan")])[0]["mean_c"])
        with self.assertRaises(ValueError): aggregate([1.0],window=True)
        with self.assertRaises(ValueError): aggregate([1.0],window=2.5)
    ## @brief Test: malformed filters and topics are refused up front (added 1 January 2027).
    def test_malformed_filter_refused(self):
        for bad in ("", "a/#/b", "lab/sen+sor", "lab/#x", "#/x", None):
            with self.assertRaises(ValueError): LocalRouter().subscribe(bad, print)
        got=[];r=LocalRouter();r.subscribe("lab/+/summary",got.append)
        r2=LocalRouter();r2.subscribe("lab/+/summary",got.append)
        with self.assertRaises(ValueError): r2.publish("",{"x":1})
        self.assertEqual(got,[])  # nothing delivered before the refusal
        self.assertTrue(topic_matches("lab/#","lab/a/b"))
        self.assertFalse(topic_matches("lab/+/summary","lab/a/b/summary"))
