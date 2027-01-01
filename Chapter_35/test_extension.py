# SPDX-License-Identifier: MIT
## @file test_extension.py
# @brief AI from the Ground Up - Chapter 35.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

import unittest
from extension_project import (sample, apparent_frequency, alias_frequency,
                               simulate_delivery, RetainedStore)
## @brief Unit tests for extension_project.py.
class T(unittest.TestCase):
    ## @brief Test: alias.
    def test_alias(self):
        self.assertEqual(alias_frequency(9, 10), 1)
        self.assertEqual(alias_frequency(9, 40), 9)
    ## @brief Test: estimates.
    def test_estimates(self):
        self.assertAlmostEqual(apparent_frequency(sample(9, 10), 10), 1.0, delta=0.15)
        self.assertAlmostEqual(apparent_frequency(sample(9, 40), 40), 9.0, delta=0.15)
    ## @brief Test: QoS delivery semantics, including QoS 1 duplicates.
    def test_qos_delivery(self):
        self.assertEqual(simulate_delivery(0, dropped=True), 0)
        self.assertEqual(simulate_delivery(0), 1)
        self.assertEqual(simulate_delivery(1, ack_lost=True), 2)  # duplicate: deduplicate by seq
        self.assertEqual(simulate_delivery(2, ack_lost=True), 1)
        with self.assertRaises(ValueError): simulate_delivery(3)
    ## @brief Test: retained messages reach a late wildcard subscriber.
    def test_retained_messages(self):
        store = RetainedStore()
        store.retain("lab/sensor/summary", {"mean_c": 23.5})
        store.retain("lab/door/state", {"open": False})
        self.assertEqual(store.for_new_subscriber("lab/+/summary"),
                         [("lab/sensor/summary", {"mean_c": 23.5})])
        self.assertEqual(len(store.for_new_subscriber("lab/#")), 2)
        store.retain("lab/door/state", None)  # clearing a retained message
        self.assertEqual(len(store.for_new_subscriber("lab/#")), 1)
    ## @brief Test: a malformed filter is refused even with nothing retained (added 1 January 2027).
    def test_retained_malformed_filter(self):
        with self.assertRaises(ValueError): RetainedStore().for_new_subscriber("lab/#/x")
if __name__ == "__main__": unittest.main()
